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

# Dạng 17: Ứng dụng thực tế về tỉ lệ chế biến sản phẩm và quy đổi đơn vị tấn, kg, g
def bt_dang17_p2_b3_c6_ds7(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tan_tho = random.choice([2, 3, 4])
        kg_tp = tan_tho * 800
        
        so_hop = random.choice([500, 600])
        kg_tp_hop = (so_hop * 400) // 1000
        kg_tho_hop = (kg_tp_hop * 125) // 100
        
        tho_test = random.choice([300, 400])
        tp_test = (tho_test * 8) // 10
        hao_hut = tho_test - tp_test

        noidungcauhoi = ('''Để làm ra $100\\text{ kg}$ hạt điều rang muối thành phẩm, một cơ sở chế biến cần sử dụng $125\\text{ kg}$ hạt điều thô. Biết khối lượng thành phẩm tỉ lệ thuận với khối lượng nguyên liệu đầu vào. Xét tính đúng sai của các khẳng định sau:''')

        nb_da_1_d = '\\True Tỉ số giữa khối lượng hạt điều thành phẩm và khối lượng hạt điều thô là $0,8$'
        nb_da_1_s = 'Tỉ số giữa khối lượng hạt điều thành phẩm và khối lượng hạt điều thô là $1,25$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Tỉ số giữa khối lượng hạt điều thành phẩm và khối lượng hạt điều thô là $\\dfrac{100}{125} = 0,8$.''')

        th_da_1_d = '\\True Từ $%s\\text{ tấn}$ hạt điều thô, cơ sở sẽ thu được $%s\\text{ kg}$ hạt điều rang muối thành phẩm' % (tan_tho, kg_tp)
        th_da_1_s = 'Từ $%s\\text{ tấn}$ hạt điều thô, cơ sở sẽ thu được $%s\\text{ kg}$ hạt điều rang muối thành phẩm' % (tan_tho, tan_tho * 1250)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Đổi $%s\\text{ tấn} = %s\\text{ kg}$. Khối lượng hạt điều thành phẩm thu được là $%s \\cdot 0,8 = %s$ ($\\text{kg}$).''' % (tan_tho, tan_tho*1000, tan_tho*1000, kg_tp))

        vd_da_1_d = '\\True Để đóng gói đủ $%s\\text{ hộp}$ điều thành phẩm (mỗi hộp nặng $400\\text{ g}$), cơ sở cần dùng $%s\\text{ kg}$ hạt điều thô' % (so_hop, kg_tho_hop)
        vd_da_1_s = 'Để đóng gói đủ $%s\\text{ hộp}$ điều thành phẩm (mỗi hộp nặng $400\\text{ g}$), cơ sở cần dùng $%s\\text{ kg}$ hạt điều thô' % (so_hop, kg_tp_hop)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Khối lượng thành phẩm cần có là $%s \\cdot 400 = %s\\text{ g} = %s\\text{ kg}$. Khối lượng hạt điều thô cần dùng là $\\dfrac{%s}{0,8} = %s$ ($\\text{kg}$).''' % (so_hop, so_hop*400, kg_tp_hop, kg_tp_hop, kg_tho_hop))

        vdc_da_1_d = '\\True Nếu dùng $%s\\text{ kg}$ hạt điều thô thì lượng hao hụt trong quá trình chế biến là $%s\\text{ kg}$' % (tho_test, hao_hut)
        vdc_da_1_s = 'Nếu dùng $%s\\text{ kg}$ hạt điều thô thì lượng hao hụt trong quá trình chế biến là $%s\\text{ kg}$' % (tho_test, hao_hut - 10)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Từ $%s\\text{ kg}$ hạt điều thô thu được $%s \\cdot 0,8 = %s\\text{ kg}$ thành phẩm. Vậy lượng hao hụt là $%s - %s = %s$ ($\\text{kg}$).''' % (tho_test, tho_test, tp_test, tho_test, tp_test, hao_hut))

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
