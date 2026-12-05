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

def bt_dang12_p2_b4_c1_ds7(self):
    # Dạng 12: Lũy thừa của một tích và một thương
    pair_1 = random.choice([
        (Fraction(25, 100), 4, 4),
        (Fraction(125, 1000), 8, 3),
        (Fraction(5, 10), 2, 5)
    ])
    dec_a, int_b, p1 = pair_1

    q_base = random.choice([6, 7, 9])
    a_neg = -2 * q_base
    p2 = 3
    quot_val = (-2) ** p2

    # (1/3 - 1/2)^2 * 36 = 1
    ans_total = 1 - quot_val + 1

    s_dec_a = fmt_dec(dec_a)

    noidungcauhoi = (
        "Cho biểu thức $E = %s^{%d} \\cdot %d^{%d} - (%d)^{%d} : %d^{%d} + \\left(\\dfrac{1}{3} - \\dfrac{1}{2}\\right)^2 \\cdot 36$. Xét tính đúng sai của các khẳng định sau:"
        % (s_dec_a, p1, int_b, p1, a_neg, p2, q_base, p2)
    )

    loigiai_nb_1 = (
        "Áp dụng công thức $a^n \\cdot b^n = (a \\cdot b)^n$, ta có $%s^{%d} \\cdot %d^{%d} = (%s \\cdot %d)^{%d} = 1^{%d} = 1$."
        % (s_dec_a, p1, int_b, p1, s_dec_a, int_b, p1, p1)
    )
    loigiai_th_1 = (
        "Áp dụng công thức $a^n : b^n = (a : b)^n$, ta có $(%d)^{%d} : %d^{%d} = (%d : %d)^{%d} = (-2)^{%d} = %d$."
        % (a_neg, p2, q_base, p2, a_neg, q_base, p2, p2, quot_val)
    )
    loigiai_vd_1 = (
        "Ta có $\\left(\\dfrac{1}{3} - \\dfrac{1}{2}\\right)^2 \\cdot 36 = \\left(-\\dfrac{1}{6}\\right)^2 \\cdot 36 = \\dfrac{1}{36} \\cdot 36 = 1$."
    )
    loigiai_vdc_1 = (
        "Vậy $E = 1 - (%d) + 1 = 1 + %d + 1 = %d$."
        % (quot_val, abs(quot_val), ans_total)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Tích $%s^{%d} \\cdot %d^{%d}$ bằng $(%s \\cdot %d)^{%d} = 1$" % (s_dec_a, p1, int_b, p1, s_dec_a, int_b, p1),
            "Tích $%s^{%d} \\cdot %d^{%d}$ bằng $%d$" % (s_dec_a, p1, int_b, p1, int_b)
        ])
        th_da_1 = random.choice([
            "\\True Thương $(%d)^{%d} : %d^{%d}$ bằng $(-2)^{%d} = %d$" % (a_neg, p2, q_base, p2, p2, quot_val),
            "Thương $(%d)^{%d} : %d^{%d}$ bằng $2^{%d} = %d$" % (a_neg, p2, q_base, p2, p2, abs(quot_val))
        ])
        vd_da_1 = random.choice([
            "\\True Tích $\\left(\\dfrac{1}{3} - \\dfrac{1}{2}\\right)^2 \\cdot 36$ có giá trị bằng $1$",
            "Tích $\\left(\\dfrac{1}{3} - \\dfrac{1}{2}\\right)^2 \\cdot 36$ có giá trị bằng $-1$"
        ])
        vdc_da_1 = random.choice([
            "\\True Giá trị của biểu thức $E$ bằng $%d$" % ans_total,
            "Giá trị của biểu thức $E$ bằng $%d$" % (1 + quot_val + 1)
        ])
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= sum("\\True" in ans for ans in answers) <= 3:
            break

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
        "\\choiceTFn \n"
        "{" + str(nb_da_1) + "}\n"
        "{" + str(th_da_1) + "}\n"
        "{" + str(vd_da_1) + "}\n"
        "{" + str(vdc_da_1) + "}\n"
        "\\loigiai{ \n"
        "\\begin{enumEX}[a)]{1} \n"
        "\\item " + str(loigiai_nb_1) + "\n"
        "\\item " + str(loigiai_th_1) + "\n"
        "\\item " + str(loigiai_vd_1) + "\n"
        "\\item " + str(loigiai_vdc_1) + "\n"
        "\\end{enumEX}} \n"
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
