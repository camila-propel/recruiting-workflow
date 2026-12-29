#!/usr/bin/env python3
"""Cliente mínimo de la API de Ashby para el workflow. Solo usa la librería estándar.

La clave va guardada como Network secret del entorno de Claude, que la agrega sola a cada pedido.
Fuera de Claude se lee de la variable de entorno ASHBY_API_KEY. Nunca la escribas en un archivo ni en un chat.
Por seguridad, los comandos que cambian algo solo muestran lo que harían. Para ejecutarlos, agregá --apply.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

BASE = "https://api.ashbyhq.com/"
RECOMMENDATIONS = {1: "Strong No", 2: "No", 3: "Yes", 4: "Strong Yes"}


class AshbyError(Exception):
    pass


def call(endpoint, body=None):
    key = os.environ.get("ASHBY_API_KEY")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json; version=1",
        # Sin este dato, Ashby bloquea los pedidos hechos con Python.
        "User-Agent": "propel-recruiting-workflow/1.0",
    }
    if key:
        headers["Authorization"] = "Basic " + base64.b64encode((key + ":").encode()).decode()
    request = urllib.request.Request(
        BASE + endpoint,
        data=json.dumps(body or {}).encode(),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response)
    except urllib.error.HTTPError as error:
        if error.code in (401, 403):
            raise AshbyError(f"{endpoint}: HTTP {error.code}. Revisá el Network secret de api.ashbyhq.com y los permisos de la clave.")
        raise AshbyError(f"{endpoint}: HTTP {error.code} {error.read().decode(errors='replace')[:500]}")
    # Ashby puede responder HTTP 200 con success: false.
    if not data.get("success"):
        raise AshbyError(f"{endpoint}: {json.dumps(data.get('errorInfo') or data.get('errors') or data)}")
    return data


def list_all(endpoint, body=None):
    body, items = dict(body or {}), []
    while True:
        data = call(endpoint, body)
        items += data.get("results") or []
        if not data.get("moreDataAvailable") or not data.get("nextCursor"):
            return items
        body["cursor"] = data["nextCursor"]


def write(args, endpoint, body):
    """Ejecuta un cambio solo con --apply."""
    if not args.apply:
        print(json.dumps({"dry_run": True, "endpoint": endpoint, "body": body}, ensure_ascii=False, indent=2))
        return None
    results = call(endpoint, body).get("results")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return results


def cmd_list(args):
    endpoints = {
        "jobs": "job.list",
        "sources": "source.list",
        "users": "user.list",
        "archive-reasons": "archiveReason.list",
        "templates": "sequenceTemplate.list",
        "forms": "feedbackFormDefinition.list",
        "interviews": "interview.list",
    }
    # Las entrevistas propias de cada búsqueda solo vienen si se piden.
    body = {"includeNonSharedInterviews": True} if args.what == "interviews" else None
    for item in list_all(endpoints[args.what], body):
        label = item.get("title") or item.get("text") or item.get("name") or item.get("email")
        if args.what == "users":
            label = f"{item.get('firstName', '')} {item.get('lastName', '')} <{item.get('email', '')}>"
        print(f"{item.get('id')}\t{label}")


def cmd_stages(args):
    for stage in list_all("interviewStage.list", {"interviewPlanId": args.interview_plan_id}):
        print(f"{stage.get('id')}\t{stage.get('type')}\t{stage.get('title')}")


def cmd_schedules(args):
    """Entrevistas registradas de una aplicación, con su ID para cancelarlas."""
    print(json.dumps(list_all("interviewSchedule.list", {"applicationId": args.application_id}),
                     ensure_ascii=False, indent=2))


def cmd_info(args):
    endpoint, field = {
        "application": ("application.info", "applicationId"),
        "sequence": ("sequence.info", "sequenceId"),
        "form": ("feedbackFormDefinition.info", "feedbackFormDefinitionId"),
    }[args.what]
    print(json.dumps(call(endpoint, {field: args.id})["results"], ensure_ascii=False, indent=2))


def cmd_add(args):
    """Carga un candidato con Credited To y Source, y lo suma a la búsqueda."""
    found = call("candidate.search", {"email": args.email} if args.email else {"name": args.name})["results"]
    if found:
        raise AshbyError("Ya existe en Ashby: " + ", ".join(f"{c.get('name')} ({c.get('id')})" for c in found))
    attribution = {"sourceId": args.source_id, "creditedToUserId": args.credited_to}
    candidate = {"name": args.name, **attribution}
    if args.email:
        candidate["email"] = args.email
    if args.linkedin:
        candidate["linkedInUrl"] = args.linkedin
    created = write(args, "candidate.create", candidate)
    candidate_id = created["id"] if created else "<id del candidato nuevo>"
    write(args, "application.create", {"candidateId": candidate_id, "jobId": args.job_id, **attribution})
    if args.note:
        write(args, "candidate.createNote", {"candidateId": candidate_id, "note": args.note})


def cmd_note(args):
    write(args, "candidate.createNote", {"candidateId": args.candidate_id, "note": args.text})


def cmd_draft(args):
    """Crea la campaña como borrador. Nunca la arranca."""
    body = {
        "candidateId": args.candidate_id,
        "applicationId": args.application_id,
        "sequenceTemplateId": args.template_id,
        "start": False,
    }
    if args.from_email:
        body["from"] = {"email": args.from_email}
    write(args, "sequence.add", body)


def cmd_edit(args):
    body = {"sequenceId": args.sequence_id, "stageId": args.stage_id}
    if args.subject:
        body["subject"] = args.subject
    if args.html_file:
        with open(args.html_file, encoding="utf-8") as handle:
            body["body"] = {"type": "text/html", "value": handle.read()}
    if len(body) == 2:
        raise AshbyError("Indicá --subject, --html-file o los dos.")
    write(args, "sequence.updateStage", body)


def cmd_start(args):
    if not args.approved:
        raise AshbyError("Falta --approved. Una campaña arranca solo con el OK de la recruiter.")
    write(args, "sequence.start", {"sequenceId": args.sequence_id})


def cmd_move(args):
    write(args, "application.changeStage", {"applicationId": args.application_id, "interviewStageId": args.stage_id})


def cmd_archive(args):
    write(args, "application.changeStage", {
        "applicationId": args.application_id,
        "interviewStageId": args.stage_id,
        "archiveReasonId": args.reason_id,
    })


def cmd_schedule(args):
    event = {
        "startTime": args.start,
        "endTime": args.end,
        "interviewers": [{"email": args.interviewer, "feedbackRequired": True}],
    }
    if args.interview_id:
        event["interviewId"] = args.interview_id
    write(args, "interviewSchedule.create", {"applicationId": args.application_id, "interviewEvents": [event]})


def cmd_cancel(args):
    write(args, "interviewSchedule.cancel", {"id": args.schedule_id})


def cmd_feedback(args):
    """El archivo JSON es un objeto {path del campo: valor}. El puntaje lo pone siempre una persona."""
    with open(args.fields_file, encoding="utf-8") as handle:
        fields = json.load(handle)
    if args.score_path in fields:
        raise AshbyError("El puntaje va en --score, no en el archivo.")
    fields[args.score_path] = {"score": args.score} if args.score_type == "Score" else str(args.score)
    print(f"Recomendación: {args.score} - {RECOMMENDATIONS[args.score]}", file=sys.stderr)
    write(args, "applicationFeedback.submit", {
        "formDefinitionId": args.form_id,
        "applicationId": args.application_id,
        "interviewEventId": args.interview_event_id,
        "userId": args.user_id,
        "feedbackForm": {"fieldSubmissions": [{"path": p, "value": v} for p, v in fields.items()]},
    })


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)

    def add(name, function, help_text, writes=True):
        sub = commands.add_parser(name, help=help_text)
        sub.set_defaults(function=function)
        if writes:
            sub.add_argument("--apply", action="store_true", help="hacer el cambio de verdad")
        return sub

    def required(sub, *names):
        for name in names:
            sub.add_argument(name, required=True)

    sub = add("list", cmd_list, "listar IDs", writes=False)
    sub.add_argument("what", choices=["jobs", "sources", "users", "archive-reasons", "templates", "forms", "interviews"])
    sub = add("stages", cmd_stages, "listar las etapas de un plan", writes=False)
    required(sub, "--interview-plan-id")
    sub = add("schedules", cmd_schedules, "ver las entrevistas de una aplicación", writes=False)
    required(sub, "--application-id")
    sub = add("info", cmd_info, "ver un registro", writes=False)
    sub.add_argument("what", choices=["application", "sequence", "form"])
    sub.add_argument("id")

    sub = add("add-candidate", cmd_add, "cargar un candidato con su atribución")
    required(sub, "--name", "--job-id", "--source-id", "--credited-to")
    for name in ("--email", "--linkedin", "--note"):
        sub.add_argument(name)
    sub = add("note", cmd_note, "agregar una nota")
    required(sub, "--candidate-id", "--text")

    sub = add("campaign-draft", cmd_draft, "crear una campaña en borrador")
    required(sub, "--candidate-id", "--application-id", "--template-id")
    sub.add_argument("--from-email")
    sub = add("campaign-edit", cmd_edit, "personalizar un mail de la campaña")
    required(sub, "--sequence-id", "--stage-id")
    sub.add_argument("--subject")
    sub.add_argument("--html-file")
    sub = add("campaign-start", cmd_start, "arrancar una campaña aprobada")
    required(sub, "--sequence-id")
    sub.add_argument("--approved", action="store_true", help="la recruiter dio el OK")

    sub = add("move", cmd_move, "mover de etapa")
    required(sub, "--application-id", "--stage-id")
    sub = add("archive", cmd_archive, "archivar con un motivo que ya existe")
    required(sub, "--application-id", "--stage-id", "--reason-id")

    sub = add("schedule", cmd_schedule, "registrar una entrevista")
    required(sub, "--application-id", "--start", "--end", "--interviewer")
    sub.add_argument("--interview-id")
    sub = add("cancel-schedule", cmd_cancel, "cancelar una entrevista registrada")
    required(sub, "--schedule-id")

    sub = add("feedback", cmd_feedback, "cargar el feedback")
    required(sub, "--form-id", "--application-id", "--interview-event-id", "--user-id", "--fields-file", "--score-path")
    sub.add_argument("--score", type=int, choices=[1, 2, 3, 4], required=True)
    sub.add_argument("--score-type", choices=["ValueSelect", "Score"], default="ValueSelect")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.function(args)
    except (AshbyError, OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
