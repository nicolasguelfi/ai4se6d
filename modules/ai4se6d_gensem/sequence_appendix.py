"""Slide sequence — optional appendix at the very end of the book: deploy your project (PRACTICE-25), for the
learners who delivered an increment (NG, board d56a, 2026-12-09: « fichier=annexe, annexe=fin, calcapp=projet »).
The deployment theory (CCSET16) stays on day 5 in the morning (sequence_deployment.py).
"""
import blocks

BLOCKS_APPENDIX = [
    # Appendix — Compare Two Models (PRACTICE-27, optional, during the first sprint) (NG, 2026-12-09)
    blocks.bck_appendix_models_title,
    blocks.bck_gensem_tryit_model_comparison,
    blocks.bck_gensem_sheet_model_comparison_steps,
    blocks.bck_project_model_grid,
    blocks.bck_gensem_sheet_model_comparison_check,
    # Appendix — Deploy Your Project (PRACTICE-28)
    blocks.bck_appendix_deploy_title,
    blocks.bck_gensem_tryit_deploy_calcapp,  # opener: optional, on your own, your project first
    blocks.bck_project_stack_adapt,  # existing projects only: --adapt, prompt (kit 979bc2b)
    blocks.bck_project_stack_adapt_check,  # step 3: --check (split, NG 2026-12-10)
    blocks.bck_project_stack_adapt_manual,  # its whole terminal path, steps 1-2
    blocks.bck_project_stack_adapt_manual_check,  # step 3 (split, NG 2026-12-10)
    blocks.bck_deploy_course_mode,
    blocks.bck_deploy_course_file,
    blocks.bck_deploy_course_file_paste,  # steps 4-6: nano, DEPLOY_USER=v07, check (NG, 2026-12-10)
    blocks.bck_deploy_course_file_trainer,  # the trainer's side (split, NG 2026-12-09)
    blocks.bck_gensem_sheet_deploy_calcapp_steps,   # your project (steps 1-2, who, step 0)
    blocks.bck_gensem_sheet_deploy_calcapp_steps1b,  # your project (steps 3-4)
    blocks.bck_gensem_sheet_deploy_calcapp_steps2,  # fallback: CalcApp (steps 5-6)
    blocks.bck_gensem_sheet_deploy_calcapp_steps2b,  # fallback: CalcApp (steps 7-10) (split, NG 2026-12-10)
    blocks.bck_gensem_sheet_deploy_calcapp_check,
]
