"""Slide — CCSET16: how GSE-One deploys (concept only, edition 2).

Facts from gensem src/activities/deploy.md: Dockerfile and .dockerignore generated only when absent
(Phase 6 Step 3, template by project type, shown for approval); phases tracked in .gse/deploy.json
(phases_completed, skipped on re-run); live-version check after deploy (healthy != correct version).
"""
# @guideline: minimalist-visual + maximize-viewport
from gse_solution import gse_solution, CMD


class BlockStyles:
    """Layout and styles come from the shared gse_solution component."""
bs = BlockStyles

_NOTES = [
    ("Trainer action", "Read and comment — nothing to type. The message: GSE-One turns the long list of deployment "
     "steps into one guided command that can be stopped and resumed; and it checks the result, not just the build."),
    ("Command — /gse-deploy", "GSE-One's deployment activity. Alone (Solo role) it walks through six phases: tools, "
     "a rented server, its security, the Coolify platform, the domain and HTTPS, then the app. In the course "
     "(Learner role) the server is ready: it only checks the course file and the remote, then deploys the app."),
    ("From the server to the live address", "The six phases: Setup, Provision (create the server), Secure (firewall, "
     "SSH hardening), Install Coolify, Configure DNS (the domain name and its certificate), Deploy Application."),
    ("Dockerfile only if absent", "When the project has no Dockerfile, GSE-One proposes one from a template that "
     "matches the project type and shows it for approval before writing it. An existing Dockerfile — CalcApp's, or "
     "the one of each course stack (TypeScript or Python) — is never replaced: the mini-projects deploy with their "
     "stack's Dockerfile as it is."),
    ("File — .gse/deploy.json", "GSE-One's deployment state: the phases completed, the server, the deployed apps. On a "
     "re-run, completed phases are skipped, so an interrupted deployment resumes where it stopped."),
    ("Checks the app answers", "After the deployment, it calls the app's address until it answers (health check) "
     "and reports healthy, unhealthy or timeout; on failure it offers to read the logs (/gse-deploy --logs)."),
    ("The live version is the one you pushed", "Healthy is not the right version: a deployment can still serve an "
     "old build. GSE-One compares what is live with your last commit and reports a mismatch."),
    ("Without the course file", "Seen on day 5 (2026-12-10): a learner without .env ran /gse-deploy, got the role "
     "question and the offer of a paid Hetzner server (about 11 EUR a month). Give the course file as soon as a "
     "sprint plans a deployment; « Solo » means: stop and ask."),
    ("Source", "GSE-One spec, activity /gse-deploy (src/activities/deploy.md): phases 1-6, live-version check."),
]


def build():
    gse_solution(
        cycle="Deployment",
        label="GSE-One solution — deployment",
        problem="Going live takes many steps a beginner does not know, and a half-done deployment is hard to resume.",
        solution=[
            ((CMD, "/gse-deploy"), " guides the whole path in one flow, from the server to the live address."),
            "It writes a Dockerfile only if your project has none, picked by project type and shown to you first: "
            "your stack's own Dockerfile is kept.",
            ("Its state is a file, ", (CMD, ".gse/deploy.json"), ": the steps already done are skipped on a re-run, "
             "so an interrupted deployment resumes."),
            "After deploying, it checks that the app answers — and that the live version is the one you pushed.",
        ],
        foot="Deploying your project: when a sprint plans it, once an increment is delivered. Ask your trainer for the "
             "course file first. Without it, /gse-deploy asks for your role and offers a paid server (« Solo »): stop "
             "and ask your trainer.",
        notes=_NOTES,
        zoom=70,  # tuned by measure (bottom <= 1000 px)
    )
