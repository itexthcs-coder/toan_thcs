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


def fmt_vn(val):
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def round_vn(val, dec='0.1'):
    d = Decimal(str(val)).quantize(Decimal(dec), rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang17_p2_b3_c9_hh8(self):
    # Dạng 17 (Thực tế): Tính kích thước đường chéo (inch) màn hình Tivi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_tv = [(60, 80, 100), (72, 96, 120), (45, 60, 75), (90, 120, 150)]
        rong, dai, cheo = random.choice(bo_tv)
        inch_val = Decimal(str(cheo)) / Decimal('2.54')
        inch_round = inch_val.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        dien_tich = rong * dai
        cheo_moi_approx = round_vn(math.sqrt((rong + 10)**2 + (dai + 10)**2), '0.01')

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4,0);\n'
            '\\coordinate (C) at (4,2.6);\n'
            '\\coordinate (D) at (0,2.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(C);\n'
            '\\fill (A) circle (1pt);\n'
            '\\fill (B) circle (1pt);\n'
            '\\fill (C) circle (1pt);\n'
            '\\fill (D) circle (1pt);\n'
            '\\node[below] at (2,0) {$%s\\text{ cm}$};\n'
            '\\node[left] at (0,1.3) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % (dai, rong)
        )

        noidungcauhoi = (
            '''Kích thước (số inch) của màn hình Tivi chữ nhật được tính theo độ dài đường chéo của màn hình đó (biết $1\\text{ inch} \\approx 2,54\\text{ cm}$). Một chiếc Tivi có chiều rộng màn hình là $%s\\text{ cm}$ và chiều dài màn hình là $%s\\text{ cm}$ như hình vẽ.%s'''
            % (rong, dai, hinh_ve)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Độ dài đường chéo của màn hình Tivi này bằng $%s\\text{ cm}$' % cheo
        nb_da_1_s = 'Độ dài đường chéo của màn hình Tivi này bằng $%s\\text{ cm}$' % (rong + dai)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Áp dụng định lí Pythagore, độ dài đường chéo màn hình Tivi là $\\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (cm)}$.''' % (rong, dai, cheo**2, cheo)

        # Ý b (th)
        th_da_1_d = '\\True Chiếc Tivi này thuộc loại màn hình khoảng $%s\\text{ inch}$ (làm tròn đến hàng đơn vị)' % inch_round
        th_da_1_s = 'Chiếc Tivi này thuộc loại màn hình khoảng $%s\\text{ inch}$ (làm tròn đến hàng đơn vị)' % (int(inch_round) + 5)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = '''Đổi sang đơn vị inch: $\\frac{%s}{2,54} \\approx %s \\approx %s\\text{ (inch)}$.''' % (cheo, round_vn(float(inch_val), '0.01'), inch_round)

        # Ý c (vd)
        vd_da_1_d = '\\True Diện tích bề mặt màn hình Tivi là $%s\\text{ cm}^2$' % dien_tich
        vd_da_1_s = 'Diện tích bề mặt màn hình Tivi là $%s\\text{ cm}^2$' % (2 * (rong + dai))
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Diện tích màn hình hình chữ nhật là $S = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.''' % (rong, dai, dien_tich)

        # Ý d (vdc)
        vdc_da_1_d = '\\True Nếu tăng cả chiều dài và chiều rộng màn hình thêm $10\\text{ cm}$ thì đường chéo mới xấp xỉ $%s\\text{ cm}$' % cheo_moi_approx
        vdc_da_1_s = 'Nếu tăng cả chiều dài và chiều rộng màn hình thêm $10\\text{ cm}$ thì đường chéo màn hình cũng tăng thêm đúng $10\\text{ cm}$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = '''Khi tăng mỗi chiều thêm $10\\text{ cm}$, kích thước mới là $%s\\text{ cm}$ và $%s\\text{ cm}$. Độ dài đường chéo mới là $\\sqrt{%s^2 + %s^2} \\approx %s\\text{ (cm)}$ (tăng thêm nhiều hơn $10\\text{ cm}$).''' % (rong + 10, dai + 10, rong + 10, dai + 10, cheo_moi_approx)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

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
