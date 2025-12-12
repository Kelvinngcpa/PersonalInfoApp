import pandas as pd
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivy.utils import platform

if platform == 'android':
    from android.permissions import request_permissions, Permission
    from android.storage import primary_external_storage_path

class PersonalInfoApp(MDApp):
    def build(self):
        layout = MDBoxLayout(orientation='vertical', padding=10, spacing=10)
        
        self.name_field = MDTextField(hint_text='Name')
        self.age_field = MDTextField(hint_text='Age')
        self.email_field = MDTextField(hint_text='Email')
        self.phone_field = MDTextField(hint_text='Phone')
        
        save_button = MDFlatButton(text='Save and Export to Excel', on_press=self.export_data)
        
        layout.add_widget(self.name_field)
        layout.add_widget(self.age_field)
        layout.add_widget(self.email_field)
        layout.add_widget(self.phone_field)
        layout.add_widget(save_button)
        
        if platform == 'android':
            request_permissions([Permission.WRITE_EXTERNAL_STORAGE, Permission.READ_EXTERNAL_STORAGE])
        
        return layout

    def export_data(self, instance):
        data = {
            'Name': [self.name_field.text],
            'Age': [self.age_field.text],
            'Email': [self.email_field.text],
            'Phone': [self.phone_field.text]
        }
        df = pd.DataFrame(data)
        
        if platform == 'android':
            dir_path = primary_external_storage_path()
            file_path = f"{dir_path}/personal_info.xlsx"
        else:
            file_path = 'personal_info.xlsx'
        
        df.to_excel(file_path, index=False)
        MDDialog(text=f"Data exported to {file_path}").open()

if __name__ == '__main__':
    PersonalInfoApp().run()
