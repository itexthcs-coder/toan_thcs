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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        s_val = float(val)
        if round(s_val * 100) == s_val * 100:
            s = str(s_val).rstrip('0').rstrip('.')
            return s.replace('.', ',')
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang9_p2_b4_c6_ds7(self):
    # Dạng 9: Ứng dụng trong Hình học phẳng: Hình chữ nhật có diện tích không đổi
    canh_hv = random.choice([6, 8, 9, 10, 12])
    S = canh_hv * canh_hv
    k_tang = random.choice([Fraction(3, 2), Fraction(5, 2), Fraction(2, 1)])
    k_str = fmt_vn(k_tang)
    r1 = Fraction(canh_hv, 2) if canh_hv % 2 == 0 else Fraction(canh_hv * 3, 2)
    d1 = Fraction(S, 1) / r1
    r1_str = fmt_vn(r1)
    d1_str = fmt_vn(d1)
    d1_sai_str = fmt_vn(d1 + 2)

    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,1.8);\n'
        '\\node[below] at (1.8,0) {$x\\text{ (cm)}$};\n'
        '\\node[left] at (0,0.9) {$y\\text{ (cm)}$};\n'
        '\\node at (1.8,0.9) {$S = %s\\text{ cm}^2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % S

    noidungcauhoi = ('Xét các hình chữ nhật có cùng diện tích bằng $%s\\text{ cm}^2$. Gọi $x\\text{ (cm)}$ và $y\\text{ (cm)}$ lần lượt là chiều dài và chiều rộng của các hình chữ nhật đó ($x \\ge y > 0$).\n' % S + hinh_ve)

    # Ý a
    nb_da_1_d = '\\True Chiều dài $x$ và chiều rộng $y$ là hai đại lượng tỉ lệ nghịch với hệ số tỉ lệ là $%s$' % S
    nb_da_1_s = 'Chiều dài $x$ và chiều rộng $y$ là hai đại lượng tỉ lệ thuận với hệ số tỉ lệ là $%s$' % S
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Diện tích hình chữ nhật là $x \\cdot y = %s$, suy ra $y = \\dfrac{%s}{x}$. Vậy chiều dài $x$ và chiều rộng $y$ tỉ lệ nghịch với nhau theo hệ số tỉ lệ là $%s$.' % (S, S, S))
    list_nb_2 = [loigiai_nb_1]

    # Ý b
    th_da_1_d = '\\True Nếu chiều dài tăng lên $%s$ lần thì chiều rộng giảm đi $%s$ lần' % (k_str, k_str)
    th_da_1_s = 'Nếu chiều dài tăng lên $%s$ lần thì chiều rộng cũng tăng lên $%s$ lần' % (k_str, k_str)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Vì $x$ và $y$ là hai đại lượng tỉ lệ nghịch nên khi chiều dài $x$ tăng lên $%s$ lần thì chiều rộng $y$ tương ứng giảm đi $%s$ lần để tích $x \\cdot y$ không đổi.' % (k_str, k_str))
    list_th_2 = [loigiai_th_1]

    # Ý c
    vd_da_1_d = '\\True Nếu chiều rộng bằng $%s\\text{ cm}$ thì chiều dài tương ứng là $%s\\text{ cm}$' % (r1_str, d1_str)
    vd_da_1_s = 'Nếu chiều rộng bằng $%s\\text{ cm}$ thì chiều dài tương ứng là $%s\\text{ cm}$' % (r1_str, d1_sai_str)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Khi chiều rộng $y = %s\\text{ cm}$, chiều dài tương ứng là $x = \\dfrac{%s}{%s} = %s\\text{ cm}$.' % (r1_str, S, r1_str, d1_str))
    list_vd_2 = [loigiai_vd_1]

    # Ý d
    vdc_da_1_d = '\\True Tồn tại duy nhất một hình chữ nhật trong nhóm này có chiều dài và chiều rộng bằng nhau (hình vuông cạnh $%s\\text{ cm}$)' % canh_hv
    vdc_da_1_s = 'Không tồn tại hình chữ nhật nào trong nhóm này có chiều dài và chiều rộng bằng nhau'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Khi $x = y$, ta có $x^2 = %s \\Rightarrow x = y = %s\\text{ cm}$ (vì $x > 0$). Hình vuông cũng là hình chữ nhật đặc biệt nên có tồn tại hình có chiều dài và chiều rộng cùng bằng $%s\\text{ cm}$.' % (S, canh_hv, canh_hv))
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        if 1 <= true_count <= 3:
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
