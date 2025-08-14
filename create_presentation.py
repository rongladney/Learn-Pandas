import re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def parse_markdown(md_content):
    """
    Parses the markdown content and splits it into slides.
    Each slide is a dictionary with 'title' and 'content'.
    """
    slides_md = md_content.strip().split('\n---\n')
    slides = []
    for slide_md in slides_md:
        lines = slide_md.strip().split('\n')

        title = ""
        title_lines = [i for i, line in enumerate(lines) if line.startswith('#')]
        if title_lines:
            title_index = title_lines[0]
            title = lines[title_index].lstrip('# ').strip()
            del lines[title_index]
            while lines and not lines[0].strip():
                del lines[0]

        content = '\n'.join(lines).strip()
        slides.append({'title': title, 'content': content})
    return slides

def create_presentation(slides, output_filename="pandas_presentation.pptx"):
    """
    Creates a PowerPoint presentation from a list of slides.
    """
    prs = Presentation()
    prs.slide_width = Inches(16)
    prs.slide_height = Inches(9)

    for i, slide_info in enumerate(slides):
        if i == 0: # Title slide
            slide_layout = prs.slide_layouts[0]
            slide = prs.slides.add_slide(slide_layout)

            title = slide.shapes.title
            title.text = slide_info['title']

            # Safely access subtitle placeholder
            if len(slide.placeholders) > 1:
                subtitle = slide.placeholders[1]
                # Clean up markdown from subtitle
                subtitle_text = slide_info['content'].replace('###', '').replace('**', '')
                subtitle.text = subtitle_text
            else:
                print("Warning: Title slide layout does not have a subtitle placeholder.")

        else: # Content slides
            slide_layout = prs.slide_layouts[1] # Title and Content
            slide = prs.slides.add_slide(slide_layout)

            title = slide.shapes.title
            title.text = slide_info['title']

            # Safely access content placeholder
            if len(slide.placeholders) > 1:
                content_placeholder = slide.placeholders[1]
                tf = content_placeholder.text_frame
                tf.clear()
                tf.word_wrap = True

                content_lines = slide_info['content'].split('\n')

                is_code_block = False
                code_buffer = []

                for line in content_lines:
                    stripped_line = line.strip()
                    if stripped_line.startswith('```'):
                        is_code_block = not is_code_block
                        if not is_code_block: # This marks the end of a code block
                            # Add the buffered code as a single paragraph
                            p = tf.add_paragraph()
                            p.text = '\n'.join(code_buffer)
                            font = p.runs[0].font
                            font.name = 'Courier New'
                            font.size = Pt(12)
                            font.color.rgb = RGBColor(0, 0, 0)
                            code_buffer = []
                        continue

                    if is_code_block:
                        # Remove python language hint for cleaner output
                        if line.strip() != '```python':
                            code_buffer.append(line)
                    elif stripped_line.startswith('*'):
                        p = tf.add_paragraph()
                        p.text = stripped_line.lstrip('* ').strip()
                        p.level = 1
                        if p.runs:
                            p.runs[0].font.size = Pt(18)
                    elif stripped_line: # Non-empty line
                        p = tf.add_paragraph()
                        p.text = stripped_line
                        p.level = 0
                        if p.runs:
                            p.runs[0].font.size = Pt(18)
            else:
                print(f"Warning: Could not find content placeholder for slide titled '{slide_info['title']}'.")

    prs.save(output_filename)
    print(f"Presentation saved as {output_filename}")

if __name__ == "__main__":
    try:
        with open("pandas_for_beginners_presentation.md", "r") as f:
            md_content = f.read()

        slides_data = parse_markdown(md_content)
        create_presentation(slides_data)

    except FileNotFoundError:
        print("Error: pandas_for_beginners_presentation.md not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
