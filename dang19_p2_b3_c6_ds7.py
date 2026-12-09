import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

# Dạng 19: Ứng dụng thực tế về tỉ lệ xích bản đồ, khoảng cách và diện tích thực tế
def bt_dang19_p2_b3_c6_ds7(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_cm_dec = random.choice(['4,2', '3,6', '4,8'])
        ab_cm_val = Decimal(ab_cm_dec.replace(',', '.'))
        ab_m = int(ab_cm_val * Decimal('250'))
        ab_cm_thuc = ab_m * 100
        
        duong_km_dec = random.choice(['2,5', '3,5'])
        duong_km_val = Decimal(duong_km_dec.replace(',', '.'))
        duong_cm_bd = int(duong_km_val * Decimal('4'))
        duong_cm_thuc = int(duong_km_val * Decimal('100000'))
        
        dai_bd, rong_bd = 3, 2
        dai_thuc, rong_thuc = dai_bd * 250, rong_bd * 250
        dt_thuc = dai_thuc * rong_thuc

        hinh_tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (3,2);\n'
            '\\node[below] at (1.5,0) {$3\\text{ cm}$};\n'
            '\\node[right] at (3,1) {$2\\text{ cm}$};\n'
            '\\node at (1.5,1) {Công viên};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = ('''Trên bản đồ quy hoạch một khu đô thị mới có tỉ lệ xích $1 : 25\\,000$, khoảng cách thực tế tỉ lệ thuận với khoảng cách đo được trên bản đồ. Hai trạm biến áp $A$ và $B$ trên bản đồ cách nhau $%s\\text{ cm}$. Xét tính đúng sai của các khẳng định sau:''' % (ab_cm_dec))

        nb_da_1_d = '\\True Khoảng cách thực tế giữa hai trạm biến áp $A$ và $B$ là $%s\\text{ m}$' % (ab_m)
        nb_da_1_s = 'Khoảng cách thực tế giữa hai trạm biến áp $A$ và $B$ là $%s\\text{ m}$' % (ab_m * 10)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Khoảng cách thực tế giữa hai trạm $A$ và $B$ là $%s \\cdot 25\\,000 = %s\\text{ cm} = %s\\text{ m}$.''' % (ab_cm_dec, ab_cm_thuc, ab_m))

        th_da_1_d = '\\True Nếu một tuyến đường thẳng trong khu đô thị có độ dài thực tế là $%s\\text{ km}$ thì trên bản đồ tuyến đường đó dài $%s\\text{ cm}$' % (duong_km_dec, duong_cm_bd)
        th_da_1_s = 'Nếu một tuyến đường thẳng trong khu đô thị có độ dài thực tế là $%s\\text{ km}$ thì trên bản đồ tuyến đường đó dài $%s\\text{ cm}$' % (duong_km_dec, duong_cm_bd * 10)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Đổi $%s\\text{ km} = %s\\text{ cm}$. Độ dài tuyến đường trên bản đồ là $\\dfrac{%s}{25\\,000} = %s$ ($\\text{cm}$).''' % (duong_km_dec, duong_cm_thuc, duong_cm_thuc, duong_cm_bd))

        vd_da_1_d = '\\True Tỉ số giữa độ dài trên bản đồ (tính bằng $\\text{cm}$) và độ dài thực tế (tính bằng $\\text{km}$) là $4$'
        vd_da_1_s = 'Tỉ số giữa độ dài trên bản đồ (tính bằng $\\text{cm}$) và độ dài thực tế (tính bằng $\\text{km}$) là $0,25$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Đổi $1\\text{ km} = 100\\,000\\text{ cm}$. Độ dài trên bản đồ ứng với $1\\text{ km}$ thực tế là $\\dfrac{100\\,000}{25\\,000} = 4\\text{ cm}$. Vậy tỉ số cần tìm là $4$.''')

        vdc_da_1_d = '\\True Một công viên hình chữ nhật trên bản đồ có chiều dài $3\\text{ cm}$ và chiều rộng $2\\text{ cm}$ (như hình vẽ) thì diện tích thực tế của công viên là $%s\\text{ m}^2$%s' % (dt_thuc, hinh_tikz)
        vdc_da_1_s = 'Một công viên hình chữ nhật trên bản đồ có chiều dài $3\\text{ cm}$ và chiều rộng $2\\text{ cm}$ (như hình vẽ) thì diện tích thực tế của công viên là $1500\\text{ m}^2$%s' % (hinh_tikz)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Chiều dài thực tế của công viên là $3 \\cdot 25\\,000 = 75\\,000\\text{ cm} = %s\\text{ m}$. Chiều rộng thực tế của công viên là $2 \\cdot 25\\,000 = 50\\,000\\text{ cm} = %s\\text{ m}$. Diện tích thực tế của công viên là $%s \\cdot %s = %s$ ($\\text{m}^2$).''' % (dai_thuc, rong_thuc, dai_thuc, rong_thuc, dt_thuc))

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break

        list_nb_1, list_th_1, list_vd_1, list_vdc_1 = [nb_da_1], [th_da_1], [vd_da_1], [vdc_da_1]
        list_nb_2, list_th_2, list_vd_2, list_vdc_2 = [loigiai_nb_1], [loigiai_th_1], [loigiai_vd_1], [loigiai_vdc_1]

        combined_nb = list(zip(list_nb_1, list_nb_2))
        combined_th = list(zip(list_th_1, list_th_2))
        combined_vd = list(zip(list_vd_1, list_vd_2))
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)

        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

        content = ('\\begin{minipage}{\\textwidth} \n'
                   '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
                   '\\choiceTFn \n'
                   '{' + str(shuffled_answers_nb[0]) + '}\n'
                   '{' + str(shuffled_answers_th[0]) + '}\n'
                   '{' + str(shuffled_answers_vd[0]) + '}\n'
                   '{' + str(shuffled_answers_vdc[0]) + '}\n'
                   '\\loigiai{ \n'
                   '\\begin{enumEX}[a)]{1} \n'
                   '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
                   '\\item ' + str(shuffled_solutions_th[0]) + '\n'
                   '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
                   '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
                   '\\end{enumEX}} \n'
                   '\\end{ex}\n \\end{minipage}\n\n')
    return content
