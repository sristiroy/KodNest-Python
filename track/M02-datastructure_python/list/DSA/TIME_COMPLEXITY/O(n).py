def find_paper(papers, name):
    for paper in papers:
        if paper == name:
             return True
    return False 
paper = ["Anita", "Baharat", "Karan", "Diya"]
search_name = "Karan"
result = find_paper(paper , search_name)
if result:
    print("Paper found")
else:
    print("Paper not found")