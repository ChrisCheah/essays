#!/usr/bin/env python3
"""Update Excel file with final scores from FinalScore.MD"""
from openpyxl import load_workbook

# Read FinalScore.MD to extract final scores
final_scores = {}
with open('uow2026/FinalScore.MD', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for line in lines:
        if line.strip().startswith('|') and '|' in line:
            parts = [p.strip() for p in line.split('|')]
            if len(parts) > 11 and parts[1] and parts[2]:  # Has number and name
                try:
                    # Try to parse the row
                    if parts[1].isdigit():
                        student_num = parts[1]
                        name = parts[2]
                        total = parts[-2]  # Second to last column (before closing |)
                        if total and total != 'Total':
                            try:
                                total_score = float(total)
                                final_scores[student_num] = (name, total_score)
                                print(f"Found: {student_num} - {name} = {total_score}")
                            except Exception:
                                pass
                except Exception:
                    pass

print(f"\nTotal students extracted: {len(final_scores)}")

# Load Excel workbook
excel_file = 'uow2026/Judging Rubrics for Industry Panel.xlsx'
wb = load_workbook(excel_file)
ws = wb.active

print(f"\nProcessing Excel sheet: {ws.title}")

# Update Excel with final scores
updated_count = 0
for row_num, row in enumerate(ws.iter_rows(min_row=4, max_row=26), start=4):
    student_num = row[0].value  # Column A
    if student_num and str(student_num).strip():
        student_num_str = str(student_num).zfill(2)  # Pad with zero if needed
        if student_num_str in final_scores:
            name, final_score = final_scores[student_num_str]
            # Column N (14th column) is the Final Score column
            ws.cell(row=row_num, column=14).value = final_score
            print(f"Updated row {row_num}: {student_num_str} - {name} = {final_score}")
            updated_count += 1

print(f"\nUpdated {updated_count} rows")

# Save the workbook
wb.save(excel_file)
print(f"Saved: {excel_file}")
