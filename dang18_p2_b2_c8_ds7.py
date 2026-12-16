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

def bt_dang18_p2_b2_c8_ds7(self):
    # Dạng 18 (Ứng dụng thực tế): Lấy bóng trong hộp & gọi ngẫu nhiên học sinh trong tổ lên bảng
    n_eq = random.choice([8, 10, 12, 15])
    n_extra = random.choice([2, 4])
    noidungcauhoi = ('Một tổ học sinh của lớp $7A$ gồm $%s$ bạn nam và $%s$ bạn nữ. Giáo viên chọn ngẫu nhiên một bạn trong tổ lên bảng giải toán. Xét các khẳng định sau:' % (n_eq, n_eq))

    nb_da_1_d = '\\True Hai biến cố $A$: "Bạn được chọn là nam" và $B$: "Bạn được chọn là nữ" là hai biến cố đồng khả năng'
    nb_da_1_s = 'Hai biến cố $A$ và $B$ không đồng khả năng vì tên các bạn khác nhau'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Trong tổ có số bạn nam bằng số bạn nữ (đều $%s$ bạn) nên khả năng chọn trúng bạn nam và bạn nữ là như nhau, hai biến cố đồng khả năng.' % n_eq)

    th_da_1_d = '\\True Xác suất của biến cố $A$ và xác suất của biến cố $B$ cùng bằng $\\dfrac{1}{2}$ (hay $50\\%$)'
    th_da_1_s = 'Xác suất của biến cố $A$ bằng $\\dfrac{1}{%s}$' % n_eq
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Vì $A$ và $B$ đồng khả năng và luôn xảy ra duy nhất một trong hai biến cố này nên xác suất của mỗi biến cố bằng $\\dfrac{1}{2} = 50\\%$.')

    vd_da_1_d = '\\True Xác suất để chọn trúng một bạn cụ thể tên Minh trong tổ là $\\dfrac{1}{%s}$' % (2 * n_eq)
    vd_da_1_s = 'Xác suất để chọn trúng một bạn cụ thể tên Minh trong tổ là $\\dfrac{1}{%s}$' % n_eq
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Tổ có tổng cộng $%s + %s = %s$ học sinh đều có khả năng được chọn như nhau nên xác suất gọi trúng bạn Minh là $\\dfrac{1}{%s}$.' % (n_eq, n_eq, 2 * n_eq, 2 * n_eq))

    vdc_da_1_d = '\\True Nếu có thêm $%s$ bạn nữ chuyển vào tổ thì biến cố $B$ có khả năng xảy ra cao hơn biến cố $A$' % n_extra
    vdc_da_1_s = 'Nếu có thêm $%s$ bạn nữ chuyển vào tổ thì $A$ và $B$ vẫn là hai biến cố đồng khả năng' % n_extra
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Khi thêm $%s$ bạn nữ, tổ có $%s$ bạn nữ và $%s$ bạn nam ($%s > %s$) nên xác suất gọi được bạn nữ lớn hơn xác suất gọi được bạn nam.' % (n_extra, n_eq + n_extra, n_eq, n_eq + n_extra, n_eq))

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
