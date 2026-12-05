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


def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return "-\\dfrac{%d}{%d}" % (abs(val.numerator), val.denominator)
        return "\\dfrac{%d}{%d}" % (val.numerator, val.denominator)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ("%.6f" % val).rstrip("0").rstrip(".")
        return s.replace(".", ",")
    return str(val)

def fmt_dec(val):
    if isinstance(val, Fraction):
        val = float(val)
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = ("%.6f" % val).rstrip("0").rstrip(".")
    return s.replace(".", ",")

def fmt_signed_frac(val):
    if val >= 0:
        return "+ " + fmt_num(val)
    return "- " + fmt_num(abs(val))

def fmt_paren_neg(val):
    s = fmt_num(val)
    if val < 0:
        return "\\left(" + s + "\\right)"
    return s

def fmt_paren_dec(val):
    s = fmt_dec(val)
    if val < 0:
        return "\\left(" + s + "\\right)"
    return s

def bt_dang1_p2_b4_c1_ds7(self):
    # Dạng 1: Thứ tự thực hiện phép tính không có dấu ngoặc
    a_int = random.choice([15, 25, 35, 45, 55])
    a = Fraction(a_int, 10)
    b_int = random.choice([15, 25, 35, 45])
    b = Fraction(b_int, 10)
    base = random.choice([-2, -3, 2, 3])
    p = random.choice([3, 5, 7])
    q = random.choice([4, 8])
    k = random.choice([2, 3])
    c = Fraction(p, q)
    d = Fraction(p, q * k)

    pow_val = base ** 2
    prod_val = b * pow_val
    quot_val = c / d
    ans_val = a - prod_val + quot_val

    s_a = fmt_dec(a)
    s_b = fmt_dec(b)
    s_base = fmt_paren_dec(base)
    s_c = fmt_num(c)
    s_d = fmt_num(d)
    s_prod = fmt_dec(prod_val)
    s_prod_wrong = fmt_dec(-prod_val)
    s_quot = fmt_num(quot_val)
    s_ans = fmt_dec(ans_val)
    s_ans_wrong = fmt_dec(a + prod_val + quot_val)

    noidungcauhoi = (
        "Cho biểu thức $A = %s - %s \\cdot %s^2 + %s : %s$. Xét tính đúng sai của các khẳng định sau:"
        % (s_a, s_b, s_base, s_c, s_d)
    )

    nb_da_1 = random.choice([
        "\\True Phép tính được thực hiện đầu tiên trong biểu thức $A$ là $%s^2$" % s_base,
        "Phép tính được thực hiện đầu tiên trong biểu thức $A$ là $%s - %s$" % (s_a, s_b)
    ])
    loigiai_nb_1 = (
        "Biểu thức $A$ không có dấu ngoặc và có đầy đủ các phép tính nên ta thực hiện theo thứ tự: Lũy thừa $\\rightarrow$ Nhân và chia $\\rightarrow$ Cộng và trừ. Do đó phép tính thực hiện đầu tiên là $%s^2 = %s$."
        % (s_base, pow_val)
    )

    th_da_1 = random.choice([
        "\\True Giá trị của tích $%s \\cdot %s^2$ bằng $%s$" % (s_b, s_base, s_prod),
        "Giá trị của tích $%s \\cdot %s^2$ bằng $%s$" % (s_b, s_base, s_prod_wrong)
    ])
    loigiai_th_1 = (
        "Ta có $%s \\cdot %s^2 = %s \\cdot %s = %s$."
        % (s_b, s_base, s_b, pow_val, s_prod)
    )

    vd_da_1 = random.choice([
        "\\True Giá trị của thương $%s : %s$ bằng $%s$" % (s_c, s_d, s_quot),
        "Giá trị của thương $%s : %s$ bằng $%s$" % (s_c, s_d, fmt_num(Fraction(1, k)))
    ])
    loigiai_vd_1 = (
        "Ta có $%s : %s = %s \\cdot %s = %s$."
        % (s_c, s_d, s_c, fmt_num(Fraction(1, 1) / d), s_quot)
    )

    vdc_da_1 = random.choice([
        "\\True Giá trị của biểu thức $A$ bằng $%s$" % s_ans,
        "Giá trị của biểu thức $A$ bằng $%s$" % s_ans_wrong
    ])
    loigiai_vdc_1 = (
        "Ta có $A = %s - %s \\cdot %s^2 + %s : %s = %s - %s + %s = %s$."
        % (s_a, s_b, s_base, s_c, s_d, s_a, s_prod, s_quot, s_ans)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Phép tính được thực hiện đầu tiên trong biểu thức $A$ là $%s^2$" % s_base,
            "Phép tính được thực hiện đầu tiên trong biểu thức $A$ là $%s - %s$" % (s_a, s_b)
        ])
        th_da_1 = random.choice([
            "\\True Giá trị của tích $%s \\cdot %s^2$ bằng $%s$" % (s_b, s_base, s_prod),
            "Giá trị của tích $%s \\cdot %s^2$ bằng $%s$" % (s_b, s_base, s_prod_wrong)
        ])
        vd_da_1 = random.choice([
            "\\True Giá trị của thương $%s : %s$ bằng $%s$" % (s_c, s_d, s_quot),
            "Giá trị của thương $%s : %s$ bằng $%s$" % (s_c, s_d, fmt_num(Fraction(1, k)))
        ])
        vdc_da_1 = random.choice([
            "\\True Giá trị của biểu thức $A$ bằng $%s$" % s_ans,
            "Giá trị của biểu thức $A$ bằng $%s$" % s_ans_wrong
        ])
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= sum("\\True" in ans for ans in answers) <= 3:
            break

    combined_nb = [(nb_da_1, loigiai_nb_1)]
    combined_th = [(th_da_1, loigiai_th_1)]
    combined_vd = [(vd_da_1, loigiai_vd_1)]
    combined_vdc = [(vdc_da_1, loigiai_vdc_1)]
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
        "\\choiceTFn \n"
        "{" + str(shuffled_answers_nb[0]) + "}\n"
        "{" + str(shuffled_answers_th[0]) + "}\n"
        "{" + str(shuffled_answers_vd[0]) + "}\n"
        "{" + str(shuffled_answers_vdc[0]) + "}\n"
        "\\loigiai{ \n"
        "\\begin{enumEX}[a)]{1} \n"
        "\\item " + str(shuffled_solutions_nb[0]) + "\n"
        "\\item " + str(shuffled_solutions_th[0]) + "\n"
        "\\item " + str(shuffled_solutions_vd[0]) + "\n"
        "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
        "\\end{enumEX}} \n"
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
