# PDF extraction orchestration for Codex

Resolve `SKILL_DIR` from the installed parsepdf skill. Run preprocessing from the user's project:

```bash
bash "$SKILL_DIR/scripts/process_paper.sh" "/absolute/path/paper.pdf"
```

Use the printed configuration file path as `CONFIG_FILE`. Read that JSON with a JSON parser, not shell evaluation. It defines `pdf_file`, `base_name`, `total_pages`, `cache_dir`, and `output_dir`. Record:

- `CACHE_DIR = config.cache_dir`: this paper's pages, text, layout, header inventory, segmentation, and task artifacts.
- `OUTPUT_DIR = config.output_dir`: final Markdown/text deliverables.
- `PAPER_NAME = config.base_name`: display/output name only; never reconstruct cache paths from a title.
- `SKILL_DIR`: installed code and prompt files, independent of both directories above.

These names are context variables. When passing them to shell commands, bind them to the actual checked values with safe argument quoting. Do not `eval` JSON or source a generated shell file. Keep `PARSEPDF_WORK_DIR` consistent across preprocessing and later cache operations.

## Segment

1. Read `CACHE_DIR/config.json`, `CACHE_DIR/headers.tsv`, and `CACHE_DIR/segment_task.md`. If headers are missing, run `bash "$SKILL_DIR/scripts/extract_headers.sh" "$CACHE_DIR"`.
2. Read `assets/tasks/segment.md` from SKILL_DIR. Use the inventory and page text/layout to create `CACHE_DIR/structure.json`. Cover every body header and every page, including front matter, tables, references and appendices. Split processing units longer than six pages without discarding the original section identity.
3. If the deterministic inventory is incomplete or wrong, inspect actual page renders and correct the inventory with an explanation. It is a check, not a substitute for the PDF.

## Process the requested components

Use native authorized Codex subagents for independent components when available; otherwise process them sequentially and disclose self-review. Inherit the current model and actual tool schemas.

| Component | Packet relative to SKILL_DIR | Evidence/artifacts |
|---|---|---|
| tables | `assets/tasks/extract_tables.md` | `CACHE_DIR/tables/`, page PDFs and layout text |
| table validation | `assets/tasks/validate_tables.md` | source table, sample, units, notes, nearby text |
| figures | `assets/tasks/describe_figures.md` | rendered `CACHE_DIR/pages/page_N.pdf` |
| visual table/figure interpretation | `assets/tasks/visual_interpret_table.md`, `assets/tasks/visual_interpret_figure.md` | actual source render, not a guessed value |
| equations | `assets/tasks/convert_equations.md` | page equation and surrounding definitions |
| section text | `assets/tasks/clean_text.md` | full page ranges in `CACHE_DIR/text/` and `layout/` |

Pass absolute source and output paths to each packet. Its illustrative placeholder names do not define a different filesystem layout. Write intermediate cleaned sections and validation notes under CACHE_DIR. Clean text retains the full argument, definitions, qualifications, labels, citations and appendix content; it does not become a summary. Compare input/output content and investigate unexpectedly short sections. Empty text from scanned pages requires available OCR or visual reading; report unreadable material.

## Assemble and verify

Assemble `OUTPUT_DIR/PAPER_NAME.md` in paper order with source page markers, tables and their notes, figure descriptions, equations and references. Keep extraction and interpretation identifiable. Do not invent findings or citations.

Run the coverage gate with both explicit paths:

```bash
bash "$SKILL_DIR/scripts/verify_coverage.sh" "$CACHE_DIR" "$ASSEMBLED_FILE"
```

`ASSEMBLED_FILE` is the actual assembled Markdown path under OUTPUT_DIR. Exit 0 establishes the implemented header/page checks, not scientific validity or word-for-word completeness. Inspect the requested components against the page evidence. Fix missing sections/pages and rerun the gate before claiming complete extraction. If unable to close a gap, report the extraction as incomplete and identify the gap.

Read `assets/tasks/qa_check.md` for the final content check. Only if requested or part of full extraction without `--no-summary`, read `assets/tasks/findings_summary.md` and create a separately labeled findings summary. Preserve source/author qualification and distinguish unverified interpretation.

Return exact deliverable paths, pages processed, coverage result, component failures and any OCR/visual limitations. Copy deliverables elsewhere only when the request calls for it; never replace a manuscript or reading note by implication. For Obsidian research notes, follow the skill's checked source mapping and persistent PDF annotation sync requirements. Do not clear caches needed for review or resumption unless requested.
