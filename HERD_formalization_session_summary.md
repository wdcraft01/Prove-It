# HERD Formalization in Prove-It: Session Summary

This session worked on the Prove-It formalization of `HERD_paper.pdf`, located in
`packages/proveit/physics/quantum/QEC2/` on branch `BUFILO-HERD`.
**Nothing has been committed.**

---

## 1. Requests, in order

1. Review the formalization of **Theorem 1** (Sec. IV.A) and suggest improvements.
2. Fix three of the Theorem 1 issues:
   - move `mal_set_property` to the axioms, with a comment;
   - use the correct domain for `c`;
   - simplify the statement.
3. Review **Theorem 5**: its statement and its proof.
4. Remove stale definitions, lemmas and proof work, and add the missing axioms and documentation ("fix order" #2).
5. Implement fix #1 (the AllDistinct inconsistency) and fix #3 (the false or mis-stated lemmas), then try to finish the Theorem 5 proof end-to-end.

---

## 2. Theorem 1: every malignant set contains a non-minority portion of a BUFILO

### Review findings

- **`mal_set_property` was a theorem, but nothing proves it.**
  - It is the paper's modeling assumption.
  - It holds only with an *existential* correction `c`, not with the decoder's own correction.
- **The domain of `c` was wrong.** It should be `PowerSet(Faults)`.
- **The statement was more complex than it needed to be.**
- **The weight axioms are redundant and unrestricted.**
- **ℓ is a fixed constant.**

### Changes made

- `mal_set_property` was moved to `axioms.ipynb`:
  - It now has domain `PowerSet(Faults)` for `c`.
  - It has an explanatory markdown cell.
- The theorem was simplified to
  ```
  Forall(m, Exists(b, Weight(m ∩ b) ≥ ½·Weight(b), domain=iBUFS), domain=MALS)
  ```
  The new English statement is: *"every malignant set contains a non-minority portion of some irreducible BUFILO."*
- A supporting lemma was added: `intersect_with_sym_diff_eq_difference` (A ∩ (A △ B) = A − B).
- The proof notebook was rewritten.
  - It still reaches `%qed`.
  - A commented-out `qed_proof = …` line was restored, because the proof-printing cell needs it.

---

## 3. Theorem 5: BUFILO-generating-graph walk completeness

### Review findings

1. **The definitions were inconsistent.** `all_distinct_def` gave AllDistinct({a, a}) = FALSE. Since {a, a} = {a} and AllDistinct({a}) = TRUE, this proves FALSE.
2. **Edge faults were not well defined.** EdgeFaults was undefined on ObsSets.
3. **Axioms were missing:** the additivity of `Obs` (and of H and A_ℓ) under disjoint union.
4. **Several lemmas were false or mis-stated**, for example `sym_diff_buf_subset_not_empty_03`.
5. **Stale material had accumulated:** definitions, lemmas and proof cells from earlier designs, including States, Realizations, BufiloSequences and AllStatesGraph.

### Cleanup ("fix order" #2)

- **Removed:**
  - From `axioms.ipynb`, `common.ipynb` and `bufilo.py`: the States, AllStatesGraph, BufiloSequences and Realizations axioms, constants and classes.
  - 20 orphan proof folders.
- **Added axioms, each documented:**
  - `check_fxn_disjoint_additivity`
  - `action_fxn_disjoint_additivity`
  - `ell_not_a_detector`
- **Redefined `edge_faults_membership_def` on ObsSets:** f ∈ EdgeFaults(s, s′, G) ⇔ f ∈ Faults ∧ s′ = s △ Obs_ℓ({f}).
  - `EdgeFaultsMembership` in `bufilo.py` was rewritten to match.
  - The `__init__.py` exports were updated.
  - The demonstrations notebook was updated.

### Fix #1: AllDistinct

- **Theory:** `logic/sets/disjointness`.
- **Axiom:** `all_distinct_def` is now stated on **tuples**, `AllDistinct(ExprTuple(x_1..x_n))`, rather than on sets.
- **Theorem:** `all_distinct_singleton_set` was replaced by `all_distinct_singleton_tuple`.
- **Supporting updates:** the demonstrations and the `AllDistinct` docstring.

### Fix #3: false or mis-stated lemmas

- **Removed:**
  - `distinct_all_subset`
  - `ibuf_faults_are_distinct`
  - `sym_diff_buf_subset_not_empty_03`
  - `start_walk_nodes_as_sym_diffs`
  - `buf_path_obs`
- **Added the corrected replacement** `ibuf_remaining_obs_not_empty`: for an irreducible BUFILO b, if e ⊆ b and |e| < |b|, then Σ(b − e) ≠ ∅.
- **Added conditions to existing lemmas:**
  - `sym_diff_all_in_set_as_sym_diff` gained a `Distinct` condition.
  - `sym_diff_all_subset_split` and `sym_diff_all_disjoint_union` gained finiteness conditions, `Card(·) ∈ Natural`.
- **Added new supporting lemmas:**
  - `end_vertex_of_walk_is_vertex`
  - `error_card_is_natural_pos`
  - `difference_with_self_is_empty`
  - `difference_of_difference_with_singleton`
  - `subset_eq_with_equal_card_is_equal`
  - `obs_sets_closed_under_sym_diff`
  - `walk_step_with_realization`
  - `bufilo_fault_obs_sym_diff_is_start`
  - `remaining_obs_step`
  - `buf_gen_graph_adjacency`

### The new proof of `buf_gen_graph_walk_completeness` (reaches `%qed`)

Notation: Σ(S) = △_{f∈S} Obs_ℓ({f}).

- **The induction proposition, P(k):** there exist (e, w) such that
  - w is a walk of G^BUF;
  - Begin(w) = START;
  - End(w) = Σ(b − e);
  - e ⊆ b and |e| = k;
  - e realizes w's edge sequence.
- **Base case:** e = ∅ and w = (START), using Σ(b) = START.
- **Inductive step:**
  1. Let s = End(w). Then s ∈ ObsSets, and s ≠ ∅ by irreducibility.
  2. ν(s) ∈ s, so some remaining fault f* ∈ b − e has ν(s) ∈ Obs_ℓ({f*}).
  3. Let s′ = s △ Obs_ℓ({f*}). Then ν(s) ∈ s − s′, so s and s′ are adjacent, and f* is an edge fault of (s, s′).
  4. Extend the walk to s′. The realization becomes e ∪ {f*}, with |e ∪ {f*}| = k + 1 and End = Σ(b − (e ∪ {f*})).
- **Conclusion:**
  1. Bounded induction gives P(|b|).
  2. Then e = b, so End = Σ(∅) = ∅ = END.

### ProveIt library bug fixed

The bug was in `proveit/logic/sets/symmetric_difference/symmetric_difference_all.py`, in `SymmetricDifferenceAll.shallow_simplification`:

- **Wrong operator extraction.** When the instance element was a Function subclass such as `Obs_ℓ({f})`, the code used that element's operator as `A`. It now wraps the element in a `Lambda` unless the element is literally `A(i)`.
- **Crash on a missing domain.** The code crashed when `domain` was `None`; it now guards against that.

### Supporting lemmas proven this session

| Lemma |
|---|
| `buf_gen_graph_adjacency` |
| `remaining_obs_step` |
| `obs_sets_closed_under_sym_diff` |
| `start_is_obs_set` |
| `bufs_membership_unfolding` / `bufs_membership_folding` |
| `irreducible_bufs_membership_def` / `_unfolding` / `_folding` |
| `observable_sets_membership_unfolding` / `_folding` |
| `edge_faults_membership_unfolding` / `_folding` |

### Still unproven: Theorem 5 depends on these

- **QEC2, probably straightforward:**
  - `difference_with_self_is_empty`
  - `difference_of_difference_with_singleton`
  - `subset_eq_with_equal_card_is_equal`
  - `err_elem_is_fault`
  - `error_card_is_natural_pos`
  - `bufilo_fault_obs_sym_diff_is_start`
  - `buf_gen_graph_is_digraph`
- **QEC2, needs a real argument:**
  - `ibuf_remaining_obs_not_empty`
  - `walk_step_with_realization`
  - `end_vertex_of_walk_is_vertex`
  - `bounded_induction`
- **Needs a new axiom first:** `obs_set_of_fault_in_obs_sets`. It relies on `check_fxn_of_e_is_syndrome`, which cannot be proven from the current axioms. `action_fxn_of_e_is_0_or_1` has the same problem.
- **ProveIt library theorems with no proof yet:**
  - `any_minus_empty`
  - the subtraction membership folding and unfolding lemmas
  - `in_both_impl_not_in_sym_diff`
  - `sym_diff_all_membership_existential_unfolding`
  - `association_trinary`
  - `commutation`
  - `sym_diff_annihilation`
  - and others
- **A structural obstacle:** ProveIt keeps `SetEquiv` separate from `Equals` and has no extensionality axiom linking them. Set-*equality* lemmas therefore can't currently be proven from membership arguments.

### Other open items

- `buf_gen_graph_completeness` (the path version) is still a stub. The `Distinct(W)` condition in `PathsOf` may be vacuous.
- Some lemmas may now be unused:
  - `expr_range_entry_in_set_of_expr_range`
  - `union_of_sets_eq_set`
  - `walk_extension`

---

## 4. Verification status

| Notebook | Status |
|---|---|
| QEC2 `common.ipynb`, `axioms.ipynb`, `theorems.ipynb` | rebuilt OK |
| `logic/sets/disjointness` theory | rebuilt OK |
| `proofs/buf_gen_graph_walk_completeness` | `%qed` ✔ |
| `proofs/mal_set_contains_non_minority_subset_of_bufilo` | `%qed` ✔ |
| QEC2 `demonstrations.ipynb` | runs cleanly |
| 11 proofs of supporting lemmas listed above | `%qed` ✔ |

The notebooks were executed headlessly with `defaults.display_latex=False`, because no LaTeX is installed in this environment. The local git nbstripout filter points to a missing path, so `git status`/`git diff` show noise unless run with `-c core.attributesFile=/dev/null`.
