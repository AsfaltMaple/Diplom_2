import token
from urllib import response

import requests
import data

class BurgerAPI:

    def user_registration(self, body):
        response = requests.post(f"{data.REGISTER_URL}", json=body)
        return response

    def login_user(self, body):
        response = requests.post(f"{data.LOGIN_URL}", json=body)
        return response

    def update_user_data(self, body, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        response = requests.patch(
            f"{data.UPDATE_USER_DATA_URL}", json=body, headers=headers
        )
        return response

    def delete_user(self, token):
        response = requests.delete(
        f"{data.DELETE_USER_URL}", headers={"Authorization": token})
        return response


    def get_ingredients(self):
        response = requests.get(
            f"{data.INGREDIENTS}"
        )
        return response
    
    def order_creation(self, body, token=None):
        headers = {}
        if token:
                headers["Authorization"] = token
        response = requests.post(
            f"{data.CREATE_ORDER_URL}", json=body, headers=headers
        )
        return response

    def get_order_list(self, token=None):
        headers={}
        if token:
                headers["Authorization"] = token
        response = requests.get(
            f"{data.CREATE_ORDER_URL}", headers=headers
        )
        return response
