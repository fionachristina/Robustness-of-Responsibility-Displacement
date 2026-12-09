# Analysis data dictionary

| Concept | Study 1 source | Study 2 source | Analysis role |
| --- | --- | --- | --- |
| Randomized condition | `Condition`: 0 restricting, 1 affording | `Condition`: 1 restricting, 2 affording | Harmonized as `A=1` restricting, `A=0` affording. The reproduction table uses the source study’s affording-minus-restricting direction. |
| Ethical dilemma choice | `Dilemma_Points_recode`, `Dilemma_WrongRoom_recode`, `Dilemma_BookingFee_recode`, `Dilemma_CheckOut_recode` | Same variables | Four binary choices. A value of 1 selects the author-classified customer-disadvantaging option. Their sum checks against `UnethicalCount` (0–4). |
| Early self-responsibility | `T1Responsibility1`–`T1Responsibility4`, checked against `ResponsibilityTime1` | `T1NCThemselves` | Study 1 averages four general work-responsibility items. Study 2 uses one self-attribution rating for customer disadvantage. They are modeled on their study-specific observed supports. |
| Responsibility by actor | General self-responsibility items | `T1NC*` and `T2NC*`, suffixes `Themselves`, `Execs`, `Algorithm`, `Designer` | Study 2 gives 1–5 ratings for self, management, software, and designers. `T1AttribRespAuthority` and `T2AttribRespAuthority` store the highest external rating. |
| Recommendation-following | Eight recorded distractor items | Corresponding distractors | Six common distractors support the primary comparison. Study 2 breakfast and refund recommendations were altered and are analyzed separately. The notebook verifies response polarity against the published arm percentages. |
| Baseline and manipulation checks | `HonestyHumility`, `Conscientiousness`, `HEXACOAttention1`, `HEXACOAttention2`, `ManipCheck1` | Same variables | Trait adjustment, pre-task screening sensitivity, and reproduction of the manipulation check. One Study 2 record has a missing manipulation-check rating. |

Participant-level rows are used inside the analysis. Released tables and figures report aggregate statistics.
