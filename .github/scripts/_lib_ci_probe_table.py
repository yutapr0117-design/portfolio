#!/usr/bin/env python3
r"""_lib_ci_probe_table.py — Check 489（版確定日に手で回す道具が今の tree で動く）が回す「道具の引数と期待の出力」の表。

checks_ci_verify.py から分けた（2026-12-02・ec91d6）。別の AI の道具の PR のほぼ全部がこの表に 1 行ずつ足すので、
checks_ci_verify.py が 1,007 行になり Check 365（1 file 1,000 行の BLOCKING）を越えた。表（data）と、表を回して判定する
code（checks_ci_verify.py の 489 の節）は変わる理由が違う。行の中身は 1 字も変えていない（草案の版だけを引数で受ける）。

**行を足すとき**: `(["道具.py", "--flag", …], r"期待の出力の正規表現")` を 1 行。期待は「0 件で黙って終わる」形を通さない
正規表現にする（例: `[1-9]\d* passed`）。草案の path や版が要る行は `draft` / `draft_version` を使う。
"""
from __future__ import annotations

from pathlib import Path


def tools489(draft_version: str) -> tuple:
    """Check 489 の表。draft_version は作業中の草案の版（例: "1.5"）。"""
    draft = f"LICENSES/ACD-{draft_version}-DRAFT.txt"
    return (
        (["mutation_interrupt_selftest.py", "--self-test"], r"self-test: (?:[1-9]\d* passed / [1-9]\d* cancellation controls|skipped \(Linux /proc)"),
        (["add_law_snapshot.py", "--retrieval-self-test"], r"retrieval self-test: [1-9]\d* passed / 0 failed"),
        (["verify_dossier_quotations.py", "--self-test-summaries"], r"summary-report self-test: 5/5 passed"),
        (["record_read.py", "--self-test"], r"self-test: 10 passed"),
        (["check_deployed_freshness.py", "--dossier-self-test"], r"dossier reachability self-test: [1-9]\d* passed"),
        (["scan_draft_terms.py", "--self-test-spelling"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["_lib_legal_holes.py", "--self-test"], r"legal-holes self-test: 30 passed / 30"),
        (["consistency_timing.py", "--self-test"], r"consistency-timing self-test: 2 passed / 0 failed"),
        (["scan_draft_integrity.py", "--self-test"], r"draft integrity self-test: 25 passed / 25"),
        (["measure_trial.py", "--self-test"], r"measure-trial self-test: 9 passed / 9"),
        (["touch_last_updated.py", "--self-test"], r"touch-last-updated self-test: 7 passed / 7"),
        (["find_stale_absence.py", "--self-test"], r"find-stale-absence self-test: 115 passed / 115"),
        (["stale_version_quotes.py", "--self-test"], r"stale-version-quotes self-test: 6 passed / 6"),
        (["compare_changes_items.py", "--self-test"], r"compare-changes-items self-test: 10 passed / 10"),
        (["compare_objection_rows.py", "--self-test"], r"compare-objection-rows self-test: 6 passed / 6"),
        (["lint_external_rows.py", "--self-test"], r"lint-external-rows self-test: 5 passed / 5"),
        (["compare_parallel_clauses.py", "--self-test"], r"compare-parallel-clauses self-test: 4 passed / 4"),
        (["phrase_variants.py", "--self-test"], r"phrase-variants self-test: 3 passed / 3"),
        (["measure_pr_tree.py", "--self-test"], r"measure-pr-tree self-test: 9 passed / 9"),
        (["measure_trial_book.py", "--self-test"], r"measure-trial-book self-test: 34 passed / 34"),
        (["_lib_known_limits.py", "--self-test"], r"known-limits self-test: 11 passed / 11"),
        (["long_sentence_map.py", "--self-test"], r"long-sentence-map self-test: 5 passed / 5"),
        (["_lib_word_cap.py", "--self-test"], r"word-cap self-test: 9 passed / 9"),
        (["_lib_clarity_sites.py", "--self-test"], r"clarity-sites self-test: 12 passed / 12"),
        (["list_open_items.py", "--self-test-pass-fail"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["list_open_items.py", "--self-test-advisory"], r"self-test: [1-9]\d* passed; 0 failed"),
        # 本体を最後まで回す (2026-12-09・統合の指摘): self-test だけでは、写しのヘッダの新しい形 (Applied to の `;`) で本体が
        #   ValueError で落ちても緑のままで、全部の改善項目の一覧が 3 日黙って落ちていた (4557bbf41 から)
        #   本体は GitHub を呼ばない (2026-12-23・機械層): run_rows が CHECK489_OFFLINE を渡し、一覧の gh の行は「数えていない」になる。
        #   env が子に届かなくなると、手元の 1 回ごとに API を 4 回呼ぶ形に黙って戻るので、その行まで照らす
        (["list_open_items.py"], r"(?ms)^# ACD の開いている項目（list_open_items.py の出力.*Check 489 の中では gh を呼ばない"),
        (["measure_law_coverage.py"], r"(?m)^# 提出対象のどの条にも当たっていない法令・判例の写し \d+"),
        (["make_redline.py", "--identity-self-test"], r"redline identity self-test: [1-9]\d* passed"),
        (["make_redline.py", "--change-items-self-test"], r"redline change items self-test: [1-9]\d* passed"),
        (["moved_clauses.py", "--effect-stamp-self-test"], r"effect-stamp self-test: [1-9]\d* passed"),
        (["generate_spdx_license_xml.py", "--identity-self-test"], r"identity self-test: [1-9]\d* passed / 0 failed"),
        (["prepare_gate_reading.py", "--self-test-publication"], r"self-test: [1-9]\d* passed; 0 failed"),
        (["measure_legal_uncertainty.py", "--self-test-trials"], r"trial-state-controls: 12/12 passed"),
        (["measure_clause_clarity.py", "--self-test-source"], r"SPDX identity controls: 9/9 passed"),
        (["measure_legal_uncertainty.py", "--self-test-submission"], r"submission-reading-controls: 9/9 passed"),
        (["renumber_refs.py", "--read-inputs-self-test"], r"read-inputs self-test: 13 passed / 13"),
        (["_selftest_reviewed_identity.py"], r"reviewed-identity self-test: 52/52 passed; source bytes unchanged=True"),
        (["update_binary_aio_organization.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_selftest_dossier_delivery.py"], r"dossier delivery self-test: 16 / 16 passed"),
        (["add_round.py", "--sender-self-test"], r"sender self-test: [1-9]\d* passed / 0 failed"),
        (["add_round.py", "--output-self-test"], r"output self-test: [1-9]\d* passed / 0 failed"),
        (["add_round.py", "--selector-self-test"], r"round selector self-test: [1-9]\d* passed"),
        (["prepare_submission_attachment.py", "--self-test"], r"attachment-self-test: 30/30 passed"),
        (["rotate_mutation_samples.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_selftest_rule_length.py"], r"rule length self-test: 12 / 12 passed"),
        (["_selftest_mbox_envelopes.py"], r"mbox envelope self-test: 64/64 passed; protected unchanged=True"),
        # 言い換えの表の範囲・列・小項の展開 (2026-12-01・#5001 の案): 範囲を両端だけに縮める退行は表の行数が少し減るだけで黙る
        (["paraphrase_sheet.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["record_read.py", "--self-test-target"], r"target self-test: 7 passed / 7"),
        (["verify_dossier_quotations.py", "--self-test-source-dates"], r"source-dates self-test: 7 passed / 7"),
        (["verify_dossier_quotations.py", "--self-test-long-quotes"], r"long-quotes self-test: 9 passed / 9"),
        (["build_private_phrase_hashes.py", "--self-test-sources"], r"private source self-test: 8 passed"),
        (["_lib_quotation_faces.py", "--self-test-source-urls"], r"source-URI self-test: [1-9]\d* passed"),
        (["verify_dossier_attribution.py", "--self-test-attribution"], r"self-test: 41/41 attribution checks passed"),
        (["verify_dossier_quotations.py", "--self-test-fetch-scope"], r"fetch-scope self-test: 8 passed / 8"),
        (["verify_dossier_quotations.py", "--self-test-rounds"], r"self-test-rounds: [1-9]\d* passed"),
        (["list_open_items.py", "--self-test-trials"], r"trial self-test: [1-9]\d* passed"),
        (["list_open_items.py", "--self-test-legal-sources"], r"legal source self-test: 7 passed"),
        (["measure_clause_overlap.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["make_redline.py", "--self-test-duplicates"], r"self-test: 24/24 duplicate part checks passed"),
        (["moved_clauses.py", "--self-test"], r"self-test: 11 passed"),
        (["make_redline.py", "--input-hash-self-test"], r"input-hash-self-test: 20/20 passed"),
        (["clause_ref_lint.py", "--reference-self-test"], r"reference-self-test: [1-9]\d* passed, 0 failed"),
        (["clause_ref_lint.py", "--self-test-version-owner"], r"version-owner self-test: [1-9]\d* passed"),
        (["measure_list_verbosity.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_list_verbosity.py", "--self-test-density"], r"density self-test: 6 passed / 6"),
        (["_lib_sentence_occurrences.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_lib_dossier.py", "--self-test-draft-quotes"], r"self-test: 121/121 draft quote checks passed"),
        (["checks_license_corpus.py", "--self-test-public-equivalent"], r"public-equivalent self-test: [1-9]\d* passed"),
        (["_lib_license_tables.py", "--self-test"], r"self-test: 14/14 table shape checks passed"),
        (["sync_stated_counts.py", "--self-test-inputs"], r"count input self-test: 19 passed / 19"),
        (["generate_gap_census.py", "--help"], r"usage: generate_gap_census.py"),
        (["renumber_refs.py", "--self-test-fences"], r"fenced-block self-test: 14 passed / 14"),
        (["_lib_clause_similarity.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["_lib_errata_closure.py", "--self-test"], r"errata closure self-test: [1-9]\d* passed"),
        (["_lib_spdx_population.py"], r"SPDX population self-test: 28 / 28 passed"),
        (["probe_draft_scanners.py"], r"self-test: [1-9]\d* passed"),
        (["update_binary_aio_rights.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["add_round.py", "--self-test-source-dates"], r"source-copy-dates self-test: 5 passed / 5"),
        (["add_round.py", "--selection-self-test"], r"selection-self-test: [1-9]\d* passed, 0 failed"),
        (["census_board_self_identification.py", "--count-self-test"], r"message count self-test: [1-9]\d* passed"),
        (["checks_license_entry.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["census_decision_statements.py", "--self-test-noreview"], r"noreview-conversation-self-test: [1-9]\d* passed"),
        (["_lib_census_small.py", "--self-test"], r"census-small self-test: 12 passed / 12"),
        (["record_small_reads.py", "--self-test"], r"record-small-reads self-test: 5 passed / 5"),
        (["census_board_minutes.py", "--self-test"], r"census-board-minutes self-test: 9 passed / 9"),
        (["_lib_minutes_pages.py", "--self-test"], r"minutes-pages self-test: 13 passed / 13"),
        (["check_changes_by_clause.py", "--self-test"], r"changes-by-clause self-test: 32 passed / 32"),
        # 試案の dir の道具 2 つ (.github/scripts の外)。オーナーの zip から受けた組が、元の zip と 1 byte も違わず戻る (議題 178・計約 1 秒)。
        #   系列の数と組の数は書かない —— 系列を足すたびに直さずに済むよう、「どの行も同じ・N 行以上」で見る (外れは rc=1 になる)
        (["../../docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py", "--self-test"],
         r"\A(?:[A-Z0-9-]+ [\d,]+ 組・[\d,]+ file 元の zip と同じ\s*){3,}\Z"),
        # packs-*/ は置いた時点で自動で入る (2026-12-28・それまでは束を受けるたびに行を手で足した)。系列の数は .xz の数から導くので、
        #   packs.json から 1 系列を落とすと行が足りずに鳴る。
        *[([f"../../docs/architecture/acd-1.7-trials/{d.name}/extract_packs.py", "--self-test"],
           r"\A(?:[A-Z0-9-]+ [\d,]+ 組・[\d,]+ file 元の zip と同じ\s*){%d}\Z" % len(list(d.glob("*.xz"))))
          for d in sorted((Path(__file__).resolve().parents[2] / "docs/architecture/acd-1.7-trials").glob("packs-*"))
          if (d / "extract_packs.py").is_file()],
        (["list_landed_prs.py", "--self-test"], r"list-landed-prs self-test: 4 passed / 4"),
        (["index_received_items.py", "--self-test"], r"index-received-items self-test: 25 passed / 25"),
        (["_lib_freeze_history.py", "--self-test"], r"freeze-history self-test: 8 passed / 8"),
        (["_lib_draft_quotes.py", "--self-test"], r"draft-quotes self-test: 20 passed / 20"),
        (["_lib_snapshot_forms.py", "--self-test"], r"snapshot-forms self-test: 5 passed / 5"),
        (["_lib_authoring_ai.py", "--self-test"], r"authoring-ai self-test: 15 passed / 15"),
        (["bundle_trial_prs.py", "--self-test"], r"bundle-trial-prs self-test: ([1-9]\d*) passed / \1"),
        (["read_thread.py", "--self-test-signature"], r"signature self-test: 6 passed / 6"),
        (["check_archive_groups.py"], r"archive-group-controls: 8/8 passed"),
        (["census_board_self_identification.py", "--self-test-inputs"], r"archive-input self-test: 12 passed / 12"),
        (["suggest_reflection.py", "--self-test"], r"^suggest_reflection self-test: 24/24 passed\s*$"),
        (["verify_dossier_quotations.py", "--self-test-fetch"], r"self-test-fetch: [1-9]\d* passed"),
        (["measure_quote_drift.py"], r"本文に在る断片: [1-9]\d*"),
        (["_selftest_signed_quotes.py"], r"signed quotes self-test: 17 / 17 passed"),
        (["_selftest_private_hash_compat.py"], r"private hash compatibility self-test: 18 / 18 passed"),
        (["add_law_snapshot.py", "--note-self-test"], r"note self-test: [1-9]\d* passed"),
        (["measure_quote_drift.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_quote_drift.py", "--input-self-test"], r"input self-test: [1-9]\d* passed"),
        (["_selftest_entry_roots.py"], r"entry roots self-test: 12 / 12 passed"),
        (["measure_citation_drift.py"], r"の条: [1-9]\d* 件"),
        (["find_quote_retractions.py", "--self-test-sources"], r"source-self-test: [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--min-self-test"], r"minimum words self-test: [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--input-self-test"], r"overlap input self-test: [1-9]\d* passed"),
        (["make_redline.py", "--map-self-test"], r"map self-test: [1-9]\d* passed"),
        (["measure_citation_drift.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["add_law_snapshot.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_citation_drift.py", "--self-test-classification"], r"classification self-test: [1-9]\d* passed"),
        (["add_round.py", "--month-self-test"], r"month self-test: [1-9]\d* passed"),
        (["measure_section4c.py"], r"defined terms: [1-9]\d*"),
        (["_selftest_counsel_packet.py"], r"counsel packet self-test: 33 / 33 passed"),
        (["census_license_review_archive.py", "--self-test-corpus"], r"self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test-subject"], r"subject self-test: [1-9]\d* passed"),
        (["_selftest_cache_freshness.py"], r"cache-name self-test: 8 / 8 passed"),
        (["add_round.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["discourse_posts.py", "--self-test"], r"discourse self-test: [1-9]\d* passed\n"),  # 2026-12-23・Discourse の取得・受領文・見張り
        (["clause_ref_lint.py", "--self-test-declaration"], r"declaration self-test: [1-9]\d* passed"),
        (["moved_clauses.py", "--command-self-test"], r"command-self-test: 26/26 passed"),
        (["_lib_draft_markers.py", "--self-test"], r"self-test: 18 / 18 operative-boundary checks passed"),
        (["generate_gap_census.py", "--self-test"], r"self-test: 12 passed"),
        (["measure_law_coverage.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test-sender"], r"sender self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_descriptor_carryover.py"], r"が引く条 [1-9]\d* 件"),
        (["add_law_snapshot.py", "--source-url-self-test"], r"snapshot source URL doctest: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_private_input_encoding.py"], r"private input encoding self-test: 22 / 22 passed"),
        (["check_submission_links_selftest.py"], r"submission link self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_descriptor_carryover.py", "--self-test"], r"self-test: 20/20 passed"),
        (["_selftest_redline_matching.py"], r"redline text matching self-test: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_revision_draft.py"], r"revision draft self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_clause_clarity.py", "--diff"], r"ACD-\S+ draft +[1-9]"),
        (["verify_dossier_quotations.py", "--self-test-sources"], r"self-test: [1-9]\d* passed"),
        (["generate_gap_census.py", "--self-test-reviewed"], r"self-test: [1-9]\d* passed"),
        (["measure_legal_uncertainty.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["measure_clause_clarity.py", "--self-test"], r"clarity delta self-test: 10 / 10"),
        (["_selftest_ledger_revision.py"], r"ledger revision self-test: [1-9]\d* / [1-9]\d* passed"),
        (["_selftest_sheet_outputs.py"], r"sheet output self-test: [1-9]\d* / [1-9]\d* passed"),
        (["measure_clause_overlap.py", "--self-test-references"], r"clause reference controls: (\d+) / \1\b"),
        (["apply_swap_table.py", "--self-test"], r"OK: 表を 1 か所だけに当て、番号を二重に付け替えない"),
        (["measure_patent_reach.py", "--self-test-sources"], r"source self-test: [1-9]\d* passed"),
        (["_selftest_topic_wrapping.py"], r"topic wrapping self-test: 36 / 36 passed"),
        (["verify_dossier_quotations.py", "--self-test-normalization"], r"self-test: [1-9]\d* passed"),
        (["_lib_descriptor_json_probe.py", "--self-test"], r"self-test: [1-9]\d*/[1-9]\d* descriptor JSON checks passed"),
        (["measure_clause_overlap.py", "--compare", draft, draft], r"依拠するドシエの箇所 .*: 0 —— 外向き 0"),
        (["measure_clause_overlap.py", "--self-test-reliance-wrap"], r"self-test-reliance-wrap: [1-9]\d* passed"),
        (["prepare_version_freeze.py", "--report", draft_version], r"全部読む面: \d+ 行"),
        (["_lib_dossier.py", "--self-test-register"], r"dated addition self-test: 21 passed / 21"),
        (["pdf_text.py", "--self-test"], r"pdf text self-test: [1-9]\d* passed"),
        (["_lib_draft_counts.py", "--self-test"], r"changelist cost self-test: [1-9]\d* passed"),
        (["_lib_quotation_faces.py", "--self-test"], r"self-test: 30 / 30 case-source boundary checks passed"),
        (["_lib_quotation_faces.py", "--self-test-empty-faces"], r"empty-faces doctest: 8 / 8 passed"),
        (["renumber_refs.py", "--self-test-inputs"], r"input-identity self-test: 9 passed / 9"),
        (["pdf_text.py", "--stream-self-test"], r"stream-self-test: [1-9]\d* passed"),
        (["_lib_entry_wait.py", "--self-test"], r"entry-wait self-test: 18 passed / 18"),
        (["record_read.py", "--self-test-population"], r"population self-test: 5/5 passed"),
        (["record_read.py", "--self-test-dates"], r"date self-test: 13/13 passed"),
        (["_selftest_record_read_entry.py"], r"record entry self-test: [1-9]\d* / [1-9]\d* passed"),
        (["_lib_quote_context.py", "--self-test"], r"quote context self-test: 12 / 12 passed"),
        (["checks_license_register_structure.py", "--self-test-objection-progress"], r"objection-progress self-test: [1-9]\d* passed"),
        (["find_quote_retractions.py", "--self-test-voices"], r"self-test-voices: 10/10 passed"),
        (["measure_list_verbosity.py", "--self-test-voices"], r"self-test-voices: 9/9 passed"),
        (["prepare_gate_reading.py", "--argument-self-test"], r"argument-self-test: 28/28 passed"),
        (["_selftest_writer_arguments.py", "--self-test"], r"writer argument self-test: 64 / 64 passed"),
        (["_lib_archive_format.py", "--self-test"], r"archive-input self-test: 36/36 passed"),
        (["verify_submission_message.py", "--self-test"], r"self-test: [1-9]\d* passed"),
        (["read_archive_message_selftest.py"], r"self-test: [1-9]\d* passed"),
        (["_selftest_round_boundary.py"], r"round-boundary self-test: 15 passed / 15; original unchanged=True"),
        (["_selftest_case_local_sources.py"], r"local source self-test: 38/38"),
        # 自己検査の入口が在るのに、この表にも Check にも無かった 3 つ (2026-12-03・機械層の棚卸し。CI のどこからも回っていなかった)
        (["_lib_draft_faces.py", "--self-test"], r"468y reference self-test: ([1-9]\d*)/\1 passed"),
        (["_lib_rounds_inventory.py", "--self-test"], r"self-test: ([1-9]\d*) / \1 inventory checks passed"),
        (["census_board_self_identification.py", "--self-test"], r"self-test: ([1-9]\d*) passed / \1"),
        # 別の AI の PR の差分の選り分け (採掘の手の版を取り込んだ・2026-12-04)
        (["screen_pr_diff.py", "--self-test"], r"screen-pr-diff self-test: ([1-9]\d*) passed / \1"),
        # 落ちた門の版を提出しない適用の版として確定する口 (議題 66・2026-12-04)
        (["prepare_version_freeze.py", "--self-test-despite-gate"], r"despite-gate self-test: 9 passed / 9"),
        (["_lib_changelist_appendix.py"], r"appendix doctest: 4 passed / 4"),
        (["prepare_version_freeze.py", "--self-test-extra-lists"], r"extra-lists self-test: 9 passed / 9"),
        (["prepare_gate_reading.py", "--self-test-new-gate"], r"new-gate self-test: 7 passed / 7"),
        (["quote_clause_binding.py", "--self-test"], r"quote-clause binding self-test: 26 passed / 26"),
        (["retire_freeze_orphans.py", "--self-test"], r"retire self-test: 7 passed / 7"),
        (["prepare_effect_reading.py", "--self-test"], r"effect-reading self-test: 9 passed / 9"),
        (["_lib_defer489.py", "--self-test"], r"defer489 self-test: 45 passed / 45"),
        (["fetch_osi_watch.py", "--self-test-weekly"], r"weekly pages self-test: 5 passed"),
    )


_FAIL_LINE = None


def failure_excerpt(stdout: str, stderr: str, limit: int = 4) -> str:
    """Check 489 で落ちた道具の出力から、どの対照が落ちたかを示す行を拾う (2026-12-03・統合の観測: 末尾 160 字だけでは
    mutation_interrupt_selftest の 8 件のどれが落ちたかを読めなかった)。失敗を名指す行を最大 limit 行、最後に末尾の 1 行。

    >>> failure_excerpt('case a ok\\n{"mode": "gate", "ok": false}\\nself-test: 7 passed / 8\\n', '')
    '{"mode": "gate", "ok": false} | self-test: 7 passed / 8'
    >>> failure_excerpt('', 'Traceback (most recent call last):\\n  x\\nRuntimeError: boom\\n')
    'RuntimeError: boom'
    """
    import re
    global _FAIL_LINE
    if _FAIL_LINE is None:
        _FAIL_LINE = re.compile(r'FAIL|"ok": false|\bFalse\b|failed|Error:|ERROR|STOP:|not ok')
    lines = [ln.strip() for ln in (stdout + "\n" + stderr).splitlines() if ln.strip()]
    picked = [ln[:200] for ln in lines if _FAIL_LINE.search(ln) and not ln.startswith("Traceback")][:limit]
    last = lines[-1][:200] if lines else ""
    if last and last not in picked:
        picked.append(last)
    return " | ".join(picked)


SLOW_SECONDS = 30   # 489d: 上限 (LIMIT_SECONDS) の半分。1 本だけで測った時間で鳴らす
SAMPLE_ROWS = 4     # mutation-probe の速い経路で、表を回す道具そのものを打つ mutation に回す行の数 (rows_for_target)
LIMIT_SECONDS = 60  # 489: 1 行の上限


def rows_for_target(rows, scripts, target: str):
    r"""mutation-probe の速い経路 (CHECK489_TARGET・2026-12-05): mutation を当てた file を名指す行と、その file を直接 import する道具の行だけ。
    当てた file が道具でない (LICENSES の文書など) か、当たる行が無ければ空 —— 呼ぶ側は全部の行を回す。間接の import で効く行を
    落としても、probe は名指しの Check が捕まらなければ gate 全体で取り直すので、判定は変わらない (速さだけの絞り込み)。

    >>> import tempfile, pathlib
    >>> d = pathlib.Path(tempfile.mkdtemp())
    >>> _ = (d / "tool_a.py").write_text("import _lib_x\n"); _ = (d / "tool_b.py").write_text("print(1)\n"); _ = (d / "_lib_x.py").write_text("")
    >>> rows = [(["tool_a.py", "--self-test"], "a"), (["tool_b.py"], "b"), (["_lib_x.py"], "x")]
    >>> [r[0][0] for r in rows_for_target(rows, d, ".github/scripts/_lib_x.py")]
    ['tool_a.py', '_lib_x.py']
    >>> rows_for_target(rows, d, "LICENSES/ACD-1.6-DRAFT.txt")
    []
    >>> len(rows_for_target(rows * 3, d, ".github/scripts/_lib_ci_probe_table.py"))
    4
    """
    import re
    from pathlib import Path
    tp = Path(target)
    if tp.suffix != ".py":
        return []
    if tp.name == "_lib_ci_probe_table.py":  # 表を回す道具そのもの: どの行にも同じに効くので、先頭の数行で鳴るかを見る (489d の閾値ほか)
        return list(rows[:SAMPLE_ROWS])
    pat = re.compile(rf"^\s*(?:from\s+{re.escape(tp.stem)}\s+import|import\s+{re.escape(tp.stem)}\b)", re.M)
    kept = []
    for row in rows:
        src = scripts / row[0][0]
        if row[0][0] == tp.name or (src.is_file() and pat.search(src.read_text(encoding="utf-8"))):
            kept.append(row)
    return kept


def run_rows(rows, root, scripts, workers: int | None = None):
    """Check 489 の表を並列に回す (2026-12-03・機械層・統合の依頼「列の速さ」)。consistency 1 回の過半が、この表の 142 本を
    1 本ずつ回す部分だった (手元 約 110〜150 秒)。8 並列で 3 回回して全行が通り、repo の file の変化 0 を確かめた (自己検査の
    「source bytes unchanged」「protected unchanged」も並列のまま通った)。

    並列の混みで伸びた行の扱い (統合の条件「489d の閾値は並列の混みで揺れない形に」): 上限で時間切れになった行と、SLOW_SECONDS を
    越えた行は、全部が終わった後に 1 本だけで回し直す。時間切れは 1 本だけでも上限を越えたときだけ失敗にし、489d は 1 本の時間で鳴らす。
    workers は CHECK489_WORKERS (1 で直列) か CPU の数。返り値は (失敗の文, 遅い行の文, 経過の秒, workers, 重い順の 5 行)。
    重い順の 5 行 (2026-12-23・機械層): 並列のときの (秒, 行)。CI の consistency の 113 秒のうち 54 秒がこの表で (CHECK_TIMING の初めての
    内訳)、手元の直列の秒は CI の並列の秒と順が違うので、どの行を削るかは CI の log のこの数で決める。
    """
    import os
    import re
    import subprocess
    import sys
    import time
    from concurrent.futures import ThreadPoolExecutor

    # CHECK489_OFFLINE (2026-12-23・機械層): 表の道具は GitHub などの網を呼ばない (list_open_items の本体が手元の 1 回ごとに
    #   API を 4 回呼んでいた)。CI には gh の認証が無いので、手元と CI で同じ道を通す形でもある
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "CHECK489_OFFLINE": "1"}
    if os.environ.get("CHECK489_TARGET"):  # mutation-probe の速い経路だけ (rows_for_target・空なら全部の行)
        rows = rows_for_target(rows, scripts, os.environ["CHECK489_TARGET"]) or rows

    def one(row):
        args, _want = row
        t = time.monotonic()
        try:
            r = subprocess.run([sys.executable, str(scripts / args[0]), *args[1:]], cwd=root, text=True,
                               capture_output=True, timeout=LIMIT_SECONDS, env=env)
        except subprocess.TimeoutExpired:
            r = None
        return r, time.monotonic() - t

    workers = workers or int(os.environ.get("CHECK489_WORKERS") or 0) or (os.cpu_count() or 2)
    t0 = time.monotonic()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(one, rows))
    bad, slow = [], []
    for row, (r, seconds) in zip(rows, results):
        args, want = row
        if r is None or seconds > SLOW_SECONDS:
            r, alone = one(row)   # 混みで伸びただけかを 1 本だけで測り直す
            if r is not None and alone > SLOW_SECONDS:
                slow.append(f"{' '.join(args)}: {alone:.0f} 秒 (並列のとき {seconds:.0f} 秒)")
        if r is None:
            bad.append(f"{args[0]}: {LIMIT_SECONDS} 秒で終わらない (1 本だけで回しても)")
        elif r.returncode != 0 or not re.search(want, r.stdout):
            # どの対照が落ちたかを読めるように、失敗を名指す行を拾う (2026-12-03・統合の観測: 末尾 160 字では読めなかった)
            bad.append(f"{' '.join(args)}: rc={r.returncode} {failure_excerpt(r.stdout, r.stderr)!r}")
    top = sorted(((seconds, " ".join(args)) for (args, _w), (_r, seconds) in zip(rows, results)), reverse=True)[:5]
    return bad, slow, time.monotonic() - t0, workers, top
