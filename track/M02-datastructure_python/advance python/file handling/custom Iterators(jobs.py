class JobIterator:
    def __init__(self, jobs):

        self.jobs = jobs
        self.index = 0

    def __iter__(self):

        return self

    def __next__(self):

        if self.index < len(self.jobs):

            job = self.jobs[self.index]
            self.index += 1
            return job

        raise StopIteration

jobs = [
    "Python Developer",
    "Java Developer",
    "Frontend Developer",
    "Data Analyst"
]

job_iterator = JobIterator(jobs)
for job in job_iterator:

    print(job)

