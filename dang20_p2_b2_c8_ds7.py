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

def bt_dang20_p2_b2_c8_ds7(self):
    # Dạng 20 (Ứng dụng thực tế): Tấm bìa hình tròn chia 6 hình quạt bằng nhau (mô hình Hình 8.3)
    pt_unit = random.choice([100, 50, 200])
    p1, p2, p3 = pt_unit, 2 * pt_unit, 3 * pt_unit
    noidungcauhoi = ('Một tấm bìa cứng hình tròn được chia làm $6$ hình quạt tròn bằng nhau ghi các số $1; 2; 3; 4; 5; 6$ gắn vào trục quay có mũi tên ở tâm. Quy ước: mũi tên dừng ở ô số $1$ hoặc $2$ được $%s$ điểm; ở ô số $3$ hoặc $4$ được $%s$ điểm; ở ô số $5$ hoặc $6$ được $%s$ điểm. Khi quay tấm bìa một lần (bỏ qua trường hợp mũi tên chỉ vào vạch phân chia), xét các khẳng định sau:'
                     % (p1, p2, p3))

    nb_da_1_d = '\\True Xác suất để mũi tên dừng ở hình quạt ghi số $2$ bằng $\\dfrac{1}{6}$'
    nb_da_1_s = 'Xác suất để mũi tên dừng ở hình quạt ghi số $2$ bằng $\\dfrac{1}{3}$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Có $6$ hình quạt diện tích bằng nhau tương ứng $6$ biến cố đồng khả năng nên xác suất dừng ở ô số $2$ là $\\dfrac{1}{6}$.')

    th_da_1_d = '\\True Ba biến cố "Nhận $%s$ điểm", "Nhận $%s$ điểm", "Nhận $%s$ điểm" là ba biến cố đồng khả năng' % (p1, p2, p3)
    th_da_1_s = 'Biến cố "Nhận $%s$ điểm" có khả năng xảy ra cao hơn biến cố "Nhận $%s$ điểm"' % (p3, p1)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Mỗi mức điểm $%s; %s; %s$ đều ứng với phần hình quạt gộp bởi đúng $2$ ô bằng nhau (diện tích bằng $\\dfrac{1}{3}$ hình tròn), nên $3$ biến cố này đồng khả năng.' % (p1, p2, p3))

    vd_da_1_d = '\\True Xác suất để nhận được $%s$ điểm bằng $\\dfrac{1}{3}$' % p2
    vd_da_1_s = 'Xác suất để nhận được $%s$ điểm bằng $\\dfrac{1}{6}$' % p2
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Vì $3$ biến cố nhận $%s; %s; %s$ điểm là đồng khả năng và luôn xảy ra duy nhất một trong chúng nên xác suất nhận $%s$ điểm bằng $\\dfrac{1}{3}$.' % (p1, p2, p3, p2))

    vdc_da_1_d = '\\True Xác suất của biến cố "Số ghi trên ô dừng lại nhỏ hơn $7$" bằng $1$'
    vdc_da_1_s = 'Xác suất của biến cố "Số điểm nhận được lớn hơn hoặc bằng $%s$" bằng $\\dfrac{1}{3}$' % p1
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Tất cả các số $1; 2; 3; 4; 5; 6$ đều nhỏ hơn $7$ nên xác suất bằng $1$. Đồng thời số điểm nhận được luôn từ $%s$ điểm trở lên nên xác suất biến cố đó cũng bằng $1$, không phải $\\dfrac{1}{3}$.' % p1)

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
