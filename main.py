from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel


titanic_app = FastAPI()

model = joblib.load('log_model (1).pkl')
scaler = joblib.load('scaler (7).pkl')

Embarked_list = ['Q', 'S']
class TitanicSchema(BaseModel):
    Pclass: int
    Sex: int
    Age: int
    SibSp: int
    Parch: int
    Fare: int
    Embarked: str


@titanic_app.post('/predict/')
async def predict(titanic: TitanicSchema):
    titanic_dict = titanic.dict()


    new_embarked = titanic_dict.pop('Embarked')

    embarked1_0 = [
        1 if new_embarked == i else 0 for i in Embarked_list
    ]

    features = list(titanic_dict.values()) + embarked1_0
    data = scaler.transform([features])
    pred_class = model.predict(data)[0]
    final = "survived" if pred_class == 1 else "Died"

    return {"answer": final}

if __name__ == '__main__':
    uvicorn.run(titanic_app, host="127.0.0.1", port=8002)