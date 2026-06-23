#!/usr/bin/env python3
"""Recalculate final scores based on individual category scores"""
import re

# Weightage for each category
weightage = {
    'Problem Statement': 0.10,
    'Solution': 0.35,
    'Innovativeness': 0.10,
    'Impacts & Benefits': 0.10,
    'Practicality': 0.05,
    'Content and Clarity': 0.10,
    'Presentation Skills': 0.05,
    'Innovation and Creativity': 0.05,
    'Entrepreneurship Opportunity': 0.10
}

# Read FinalScore.MD
with open('uow2026/FinalScore.MD', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Parse the table
updated_lines = []
recalculated = []

for line_num, line in enumerate(lines):
    if line.strip().startswith('|') and line_num > 1:  # Skip header rows
        parts = [p.strip() for p in line.split('|')]
        
        if len(parts) > 11 and parts[1] and parts[2]:  # Has data
            try:
                if parts[1].isdigit():
                    # Extract scores from each column (parts[3] through parts[11])
                    student_num = parts[1]
                    name = parts[2]
                    
                    scores = []
                    for i in range(3, 12):  # Columns 3-11 contain the 9 categories
                        score_text = parts[i]
                        # Extract just the number from text like "8: Clear SME..."
                        match = re.search(r'^(\d+)', score_text)
                        if match:
                            scores.append(float(match.group(1)))
                        else:
                            scores.append(0)
                    
                    # Verify we have 9 scores
                    if len(scores) == 9:
                        # Calculate total: sum of (score * weightage) where score is 0-10, weightage sums to 1.0
                        # Result is on 0-100 scale
                        total = sum(scores[i] * list(weightage.values())[i] for i in range(9)) * 10
                        total = round(total, 1)
                        
                        # Update the line with new total
                        parts[-2] = str(total)
                        updated_line = '| ' + ' | '.join(parts[1:]) + '\n'
                        updated_lines.append(updated_line)
                        recalculated.append((student_num, name, scores, total))
                        
                        print(f"{student_num} - {name}")
                        print(f"  Scores: {scores}")
                        print(f"  Calculation: {' + '.join(f'{scores[i]}/10*{list(weightage.values())[i]}' for i in range(9))}")
                        print(f"  Total: {total}")
                        print()
                    else:
                        updated_lines.append(line)
                else:
                    updated_lines.append(line)
            except Exception as e:
                print(f"Error parsing line {line_num}: {e}")
                updated_lines.append(line)
        else:
            updated_lines.append(line)
    else:
        updated_lines.append(line)

# Write back to FinalScore.MD
with open('uow2026/FinalScore.MD', 'w', encoding='utf-8') as f:
    f.writelines(updated_lines)

print(f"\n✓ Updated {len(recalculated)} rows in FinalScore.MD")

# Now update the Excel file
from openpyxl import load_workbook

excel_file = 'uow2026/Judging Rubrics for Industry Panel.xlsx'
wb = load_workbook(excel_file)
ws = wb.active

print(f"\nUpdating Excel file: {excel_file}")

updated_excel = 0
for row_num, row in enumerate(ws.iter_rows(min_row=4, max_row=26), start=4):
    student_num = row[0].value  # Column A
    if student_num:
        student_num_str = str(student_num).zfill(2)
        for calc in recalculated:
            if calc[0] == student_num_str:
                # Update column N (14th column) with new final score
                ws.cell(row=row_num, column=14).value = calc[3]
                print(f"Updated row {row_num}: {student_num_str} - {calc[1]} = {calc[3]}")
                updated_excel += 1
                break

wb.save(excel_file)
print(f"\n✓ Updated {updated_excel} rows in Excel file")
print("\nRecalculation complete!")
