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
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang5_p2_b6_c1_ds6(self):
    mode = random.choice(["base2", "base3"])
    if mode == "base2":
        m = random.randint(3, 6)
        n = random.randint(2, 4)
        # M = 2^m * 4 * 8^n -> 4 = 2^2, 8 = 2^3 -> 8^n = 2^(3n) (Wait: let's keep explicit 2^m * 4 * 8 so grade 6 doesn't need power-of-power yet, OR write 4*8 = 2^2 * 2^3!)
        # Yes! Write: A = 2^m * 4 * 8
        total_exp = m + 2 + 3
        noidungcauhoi = "Cho biểu thức $A = 2^{%s} \\cdot 4 \\cdot 8$. Xét tính đúng, sai của các phát biểu sau:" % m
        list_nb_da_1 = [
            "\\True Viết dưới dạng lũy thừa cơ số $2$, ta có $4 = 2^2$ và $8 = 2^3$",
            "Viết dưới dạng lũy thừa cơ số $2$, ta có $8 = 2^4$",
        ]
        loigiai_nb_1 = "Vì $4 = 2 \\cdot 2 = 2^2$ và $8 = 2 \\cdot 2 \\cdot 2 = 2^3$."
        list_th_da_1 = [
            "\\True Biểu thức $A$ viết dưới dạng một lũy thừa của $2$ là $2^{%s}$" % total_exp,
            "Biểu thức $A$ viết dưới dạng một lũy thừa của $2$ là $2^{%s}$" % (m + 2),
        ]
        loigiai_th_1 = "Ta có $A = 2^{%s} \\cdot 2^2 \\cdot 2^3 = 2^{%s + 2 + 3} = 2^{%s}$." % (m, m, total_exp)
        list_vd_da_1 = [
            "\\True Khi chia $A$ cho $2^{%s}$ thì thu được kết quả bằng $2^3 = 8$" % (m + 2),
            "Khi chia $A$ cho $16$ thì thu được $2^{%s}$" % (total_exp - 2),
        ]
        loigiai_vd_1 = "Ta có $A : 2^{%s} = 2^{%s} : 2^{%s} = 2^3 = 8$; còn chia cho $16 = 2^4$ sẽ được $2^{%s}$." % (m + 2, total_exp, m + 2, total_exp - 4)
        list_vdc_da_1 = [
            "\\True Biểu thức $A$ chia hết cho $32 = 2^5$",
            "Biểu thức $A$ là một số lẻ",
        ]
        loigiai_vdc_1 = "Vì số mũ của $A$ là $%s \\ge 5$ nên $A = 2^5 \\cdot 2^{%s}$, chia hết cho $2^5 = 32$ (và là số chẵn)." % (total_exp, total_exp - 5)
    else:
        m = random.randint(2, 5)
        total_exp = m + 2 + 3
        noidungcauhoi = "Cho biểu thức $A = 3^{%s} \\cdot 9 \\cdot 27$. Xét tính đúng, sai của các phát biểu sau:" % m
        list_nb_da_1 = [
            "\\True Viết dưới dạng lũy thừa cơ số $3$, ta có $9 = 3^2$ và $27 = 3^3$",
            "Viết dưới dạng lũy thừa cơ số $3$, ta có $27 = 3^9$",
        ]
        loigiai_nb_1 = "Vì $9 = 3 \\cdot 3 = 3^2$ và $27 = 3 \\cdot 3 \\cdot 3 = 3^3$."
        list_th_da_1 = [
            "\\True Biểu thức $A$ viết dưới dạng một lũy thừa của $3$ là $3^{%s}$" % total_exp,
            "Biểu thức $A$ viết dưới dạng một lũy thừa của $3$ là $3^{%s}$" % (m * 2 * 3),
        ]
        loigiai_th_1 = "Ta có $A = 3^{%s} \\cdot 3^2 \\cdot 3^3 = 3^{%s + 2 + 3} = 3^{%s}$." % (m, m, total_exp)
        list_vd_da_1 = [
            "\\True Khi chia $A$ cho $3^{%s}$ thì thu được kết quả bằng $3^2 = 9$" % (m + 3),
            "Khi chia $A$ cho $3^2$ thì thu được kết quả là $3^{%s}$" % (total_exp + 2),
        ]
        loigiai_vd_1 = "Ta có $A : 3^{%s} = 3^{%s} : 3^{%s} = 3^2 = 9$." % (m + 3, total_exp, m + 3)
        list_vdc_da_1 = [
            "\\True Biểu thức $A$ chia hết cho $81 = 3^4$",
            "Biểu thức $A$ không chia hết cho $9$",
        ]
        loigiai_vdc_1 = "Vì $%s \\ge 4$ nên $A = 3^4 \\cdot 3^{%s}$, chia hết cho $3^4 = 81$ (và chia hết cho $9$)." % (total_exp, total_exp - 4)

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

    content = (
        '\\begin{minipage}{\\textwidth} \n'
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
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
