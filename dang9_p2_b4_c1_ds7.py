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

def bt_dang9_p2_b4_c1_ds7(self):
    # Dạng 9: Quy tắc dấu ngoặc để tính nhanh biểu thức phân số
    m1 = random.choice([11, 13, 17])
    a1 = random.choice([15, 19, 21])
    b1 = 2 * m1 - a1
    f1 = Fraction(a1, m1)
    f2 = Fraction(b1, m1)

    m2 = random.choice([7, 9])
    a2 = random.choice([4, 5, 8])
    b2 = m2 + a2
    f3 = Fraction(a2, m2)
    f4 = Fraction(b2, m2)

    k = random.choice([1, 2])
    ans = 2 + 1 - k

    s_f1 = fmt_num(f1)
    s_f2 = fmt_num(f2)
    s_f3 = fmt_num(f3)
    s_f4 = fmt_num(f4)

    noidungcauhoi = (
        "Xét biểu thức $Q = %s - \\left(%s - %s\\right) + \\left(%s - %d\\right)$. Xét tính đúng sai của các khẳng định sau:"
        % (s_f1, s_f3, s_f2, s_f4, k)
    )

    loigiai_nb_1 = (
        "Bỏ dấu ngoặc thứ nhất (có dấu $-$ đằng trước, ta đổi dấu các số hạng trong ngoặc) và bỏ dấu ngoặc thứ hai (có dấu $+$ đằng trước, ta giữ nguyên dấu), được: $Q = %s - %s + %s + %s - %d$."
        % (s_f1, s_f3, s_f2, s_f4, k)
    )
    loigiai_th_1 = (
        "Nhóm các phân số cùng mẫu số: $\\left(%s + %s\\right) = \\dfrac{%d}{%d} = 2$ và $\\left(-%s + %s\\right) = \\dfrac{%d}{%d} = 1$."
        % (s_f1, s_f2, 2 * m1, m1, s_f3, s_f4, m2, m2)
    )
    loigiai_vd_1 = (
        "Nếu đặt dấu trừ ra trước ngoặc cho hai phân số mẫu $%d$, ta phải đổi dấu cả hai số hạng nên viết thành $-\\left(%s - %s\\right)$."
        % (m2, s_f3, s_f4)
    )
    loigiai_vdc_1 = (
        "Ta có $Q = 2 + 1 - %d = %d$."
        % (k, ans)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Khi bỏ cả hai dấu ngoặc, ta được $Q = %s - %s + %s + %s - %d$" % (s_f1, s_f3, s_f2, s_f4, k),
            "Khi bỏ cả hai dấu ngoặc, ta được $Q = %s - %s - %s + %s - %d$" % (s_f1, s_f3, s_f2, s_f4, k)
        ])
        th_da_1 = random.choice([
            "\\True Nhóm các phân số cùng mẫu cho kết quả $\\left(%s + %s\\right) = 2$ và $\\left(-%s + %s\\right) = 1$" % (s_f1, s_f2, s_f3, s_f4),
            "Nhóm các phân số cùng mẫu cho kết quả $\\left(%s + %s\\right) = 2$ và $\\left(-%s + %s\\right) = -1$" % (s_f1, s_f2, s_f3, s_f4)
        ])
        vd_da_1 = random.choice([
            "\\True Nếu nhóm dấu trừ ra ngoài cho hai phân số mẫu $%d$, ta viết $-\\left(%s - %s\\right)$" % (m2, s_f3, s_f4),
            "Nếu nhóm dấu trừ ra ngoài cho hai phân số mẫu $%d$, ta viết $-\\left(%s + %s\\right)$" % (m2, s_f3, s_f4)
        ])
        vdc_da_1 = random.choice([
            "\\True Giá trị của biểu thức $Q$ bằng $%d$" % ans,
            "Giá trị của biểu thức $Q$ bằng $%d$" % (ans + 2)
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
