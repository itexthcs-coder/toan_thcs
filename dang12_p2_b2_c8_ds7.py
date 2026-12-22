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



def fmt_num(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def fmt_set(vals):
    return '\\{' + '; '.join(str(v) for v in vals) + '\\}'

def bt_dang12_p2_b2_c8_ds7(self):
    # Dạng 12: Gieo đồng thời hai đồng xu cân đối (4 kết quả đồng khả năng SS, SN, NS, NN)
    noidungcauhoi = ('Gieo đồng thời hai đồng xu cân đối, đồng chất (mỗi đồng xu có $2$ mặt: Sấp kí hiệu là $S$ và Ngửa kí hiệu là $N$). Biết $4$ kết quả có thể là $SS; SN; NS; NN$ đồng khả năng. Xét các khẳng định sau:')

    single_cases = [
        ('SS', 'cả hai đồng xu đều xuất hiện mặt Sấp ($SS$)'),
        ('NN', 'cả hai đồng xu đều xuất hiện mặt Ngửa ($NN$)'),
        ('SN', 'đồng xu thứ nhất Sấp và đồng xu thứ hai Ngửa ($SN$)'),
        ('NS', 'đồng xu thứ nhất Ngửa và đồng xu thứ hai Sấp ($NS$)')
    ]
    out_code, out_desc = random.choice(single_cases)
    nb_da_1_d = '\\True Xác suất để %s bằng $\\dfrac{1}{4}$' % out_desc
    nb_da_1_s = 'Xác suất để %s bằng $\\dfrac{1}{2}$' % out_desc
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Vì $4$ kết quả $SS; SN; NS; NN$ đồng khả năng và luôn xảy ra duy nhất một kết quả nên xác suất của mỗi kết quả (như $%s$) bằng $\\dfrac{1}{4}$.' % out_code)

    th_mode = random.choice(['same', 'diff'])
    if th_mode == 'same':
        th_text = 'Biến cố ``Hai mặt giống nhau ($SS$ hoặc $NN$)\'\''
    else:
        th_text = 'Biến cố ``Hai mặt khác nhau ($SN$ hoặc $NS$)\'\''
    th_da_1_d = '\\True Hai biến cố ``Hai mặt giống nhau ($SS$ hoặc $NN$)\'\' và ``Hai mặt khác nhau ($SN$ hoặc $NS$)\'\' là đồng khả năng'
    th_da_1_s = '%s có xác suất bằng $\\dfrac{1}{4}$' % th_text
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Mỗi biến cố đều gồm đúng $2$ trong $4$ kết quả đồng khả năng nên khả năng xảy ra bằng nhau (cùng bằng $\\dfrac{1}{2}$).')

    vd_cases = [
        ('xuất hiện một mặt Sấp và một mặt Ngửa', '50\\%', '25\\%',
         'Hai biến cố ``Hai mặt giống nhau\'\' và ``Một Sấp, một Ngửa\'\' đồng khả năng và luôn xảy ra duy nhất một biến cố, nên xác suất mỗi biến cố là $\\dfrac{1}{2} = 50\\%$.'),
        ('hai đồng xu xuất hiện hai mặt giống nhau', '50\\%', '25\\%',
         'Hai biến cố ``Hai mặt giống nhau ($SS; NN$)\'\' và ``Hai mặt khác nhau ($SN; NS$)\'\' đồng khả năng nên xác suất mỗi biến cố là $\\dfrac{1}{2} = 50\\%$.'),
        ('cả hai đồng xu đều xuất hiện mặt Sấp', '25\\%', '50\\%',
         'Trong $4$ kết quả đồng khả năng, chỉ có duy nhất kết quả $SS$ thuận lợi nên xác suất là $\\dfrac{1}{4} = 25\\%$.'),
        ('cả hai đồng xu đều xuất hiện mặt Ngửa', '25\\%', '50\\%',
         'Trong $4$ kết quả đồng khả năng, chỉ có duy nhất kết quả $NN$ thuận lợi nên xác suất là $\\dfrac{1}{4} = 25\\%$.')
    ]
    vd_desc, vd_true_pct, vd_false_pct, loigiai_vd_1 = random.choice(vd_cases)
    vd_da_1_d = '\\True Xác suất để %s bằng $%s$' % (vd_desc, vd_true_pct)
    vd_da_1_s = 'Xác suất để %s bằng $%s$' % (vd_desc, vd_false_pct)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_cases = [
        ('số mặt Sấp xuất hiện nhỏ hơn hoặc bằng $2$ bằng $1$',
         'có ít nhất $1$ mặt Sấp bằng $\\dfrac{1}{4}$',
         'Gieo $2$ đồng xu nên số mặt Sấp chỉ có thể là $0; 1$ hoặc $2$ (luôn $\\le 2$), xác suất bằng $1$. Còn biến cố ``Có ít nhất $1$ mặt Sấp\'\' xảy ra ở $3$ kết quả ($SS; SN; NS$) nên xác suất khác $\\dfrac{1}{4}$.'),
        ('số mặt Ngửa xuất hiện nhỏ hơn hoặc bằng $2$ bằng $1$',
         'có ít nhất $1$ mặt Ngửa bằng $\\dfrac{1}{4}$',
         'Gieo $2$ đồng xu nên số mặt Ngửa chỉ có thể là $0; 1$ hoặc $2$ (luôn $\\le 2$), xác suất bằng $1$. Còn biến cố ``Có ít nhất $1$ mặt Ngửa\'\' xảy ra ở $3$ kết quả ($NN; SN; NS$) nên xác suất khác $\\dfrac{1}{4}$.'),
        ('xuất hiện đúng $3$ mặt Sấp bằng $0$',
         'xuất hiện đúng $3$ mặt Sấp bằng $\\dfrac{1}{4}$',
         'Chỉ gieo $2$ đồng xu nên không thể có $3$ mặt Sấp (biến cố không thể), do đó xác suất bằng $0$.'),
        ('xuất hiện đúng $3$ mặt Ngửa bằng $0$',
         'xuất hiện đúng $3$ mặt Ngửa bằng $\\dfrac{1}{4}$',
         'Chỉ gieo $2$ đồng xu nên không thể có $3$ mặt Ngửa (biến cố không thể), do đó xác suất bằng $0$.')
    ]
    vdc_true_desc, vdc_false_desc, loigiai_vdc_1 = random.choice(vdc_cases)
    vdc_da_1_d = '\\True Xác suất để %s' % vdc_true_desc
    vdc_da_1_s = 'Xác suất để %s' % vdc_false_desc
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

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

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
