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


def bt_dang11_p2_b2_c4_hh9(self):
    def fmt_dec(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    bo_thong_so = [
        (10, Decimal('0.6')), (10, Decimal('0.8')), (10, Decimal('0.9')),
        (12, Decimal('0.6')), (12, Decimal('0.9')), (12, Decimal('1.2')),
        (14, Decimal('0.7')), (15, Decimal('0.9')), (15, Decimal('1.2')),
        (16, Decimal('0.8')), (18, Decimal('0.9')), (20, Decimal('1.2')),
        (20, Decimal('1.4')), (20, Decimal('1.8'))
    ]
    rong, chenh_dec = random.choice(bo_thong_so)
    tan_dec = (chenh_dec / Decimal(rong)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    chenh_str = fmt_dec(chenh_dec)
    tan_str = fmt_dec(tan_dec)

    alpha_exact = math.degrees(math.atan(float(tan_dec)))
    alpha_2dp = str(Decimal(str(alpha_exact)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
    alpha_deg = int(Decimal(str(alpha_exact)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
    alpha_deg_sai = alpha_deg + random.choice([2, 3, 4])

    ab_sq_dec = Decimal(rong)**2 + chenh_dec**2
    ab_sq_str = fmt_dec(ab_sq_dec)
    ab_val = math.sqrt(float(ab_sq_dec))
    ab_2dp = str(Decimal(str(ab_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
    ab_1dp = str(Decimal(str(ab_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
    ab_sai_dec = (Decimal(rong) + chenh_dec).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ab_sai_str = str(ab_sai_dec).replace('.', ',')

    goc2_list = [g for g in [6, 7, 8, 9, 10] if g != alpha_deg]
    goc2 = random.choice(goc2_list)
    cao2_dec = Decimal(str(rong * math.tan(math.radians(goc2)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    cao2_str = str(cao2_dec).replace('.', ',')
    double_chenh_dec = chenh_dec * 2
    double_chenh_str = fmt_dec(double_chenh_dec)
    while cao2_str == double_chenh_str:
        goc2 = random.choice([g for g in [6, 7, 8, 9, 10] if g != alpha_deg and g != goc2])
        cao2_dec = Decimal(str(rong * math.tan(math.radians(goc2)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        cao2_str = str(cao2_dec).replace('.', ',')

    noidungcauhoi = ('''Mái của một nhà kho có chiều rộng mặt bằng là $%s\\text{ m}$, phần chênh lệch độ cao giữa đỉnh mái $A$ và mép thấp $B$ là $%s\\text{ m}$. Xét tính đúng sai của các khẳng định sau:'''
                     % (rong, chenh_str))

    # a)
    nb_da_1_d = '\\True Góc nghiêng $\\alpha$ của mái nhà so với phương ngang thỏa mãn $\\tan \\alpha = \\dfrac{%s}{%s} = %s$' % (chenh_str, rong, tan_str)
    nb_da_1_s = 'Góc nghiêng $\\alpha$ của mái nhà so với phương ngang thỏa mãn $\\sin \\alpha = \\dfrac{%s}{%s} = %s$' % (chenh_str, rong, tan_str)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Trong tam giác vuông tạo bởi mái nhà, phương ngang và đoạn chênh lệch độ cao, ta có $\\tan \\alpha = \\dfrac{%s}{%s} = %s$.''' % (chenh_str, rong, tan_str))
    list_nb_2 = [loigiai_nb_1]

    # b)
    th_da_1_d = '\\True Số đo góc nghiêng $\\alpha$ làm tròn đến độ bằng $%s^\\circ$' % alpha_deg
    th_da_1_s = 'Số đo góc nghiêng $\\alpha$ làm tròn đến độ bằng $%s^\\circ$' % alpha_deg_sai
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Từ $\\tan \\alpha = %s$, bấm máy tính tìm được $\\alpha \\approx %s^\\circ \\approx %s^\\circ$.''' % (tan_str, alpha_2dp, alpha_deg))
    list_th_2 = [loigiai_th_1]

    # c)
    vd_da_1_d = '\\True Chiều rộng thực tế $AB$ của tấm lợp mái nhà kho (làm tròn đến dm) là $%s\\text{ m}$' % ab_1dp
    vd_da_1_s = 'Chiều rộng thực tế $AB$ của tấm lợp mái nhà kho (làm tròn đến dm) là $%s\\text{ m}$' % ab_sai_str
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Áp dụng định lí Pythagore, ta có $AB = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} \\approx %s\\text{ (m)} \\approx %s\\text{ (m)}$.''' % (rong, chenh_str, ab_sq_str, ab_2dp, ab_1dp))
    list_vd_2 = [loigiai_vd_1]

    # d)
    vdc_da_1_d = '\\True Nếu muốn góc nghiêng của mái là $%s^\\circ$ (với cùng chiều rộng mặt bằng $%s\\text{ m}$) thì phần chênh lệch độ cao xấp xỉ $%s\\text{ m}$' % (goc2, rong, cao2_str)
    vdc_da_1_s = 'Nếu muốn góc nghiêng của mái là $%s^\\circ$ (với cùng chiều rộng mặt bằng $%s\\text{ m}$) thì phần chênh lệch độ cao phải bằng $%s\\text{ m}$' % (goc2, rong, double_chenh_str)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Khi góc nghiêng là $%s^\\circ$, phần chênh lệch độ cao bằng $%s \\cdot \\tan %s^\\circ \\approx %s\\text{ (m)} \\neq %s\\text{ m}$.''' % (goc2, rong, goc2, cao2_str, double_chenh_str))
    list_vdc_2 = [loigiai_vdc_1]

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

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
