import faker
from faker import Faker

faker = Faker()
class JobDataFactory:


    @staticmethod
    def get_job_title(job_title_type):
        job_title_data = {
            "random":{
                "title": faker.job().title(),
                "description": faker.paragraph(),
                "file": "",
                "note": faker.paragraph(nb_sentences=5),
            },
            "invalid" : {
                "title": "",
                "description": "",
                "file": "",
                "note": "",
            }
        }
        return  job_title_data[job_title_type]
