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

def bt_dang13_p2_b4_c1_ds7(self):
    # Dạng 13: Tư duy đặt dấu ngoặc để thay đổi giá trị biểu thức
    k = random.choice([1, 2])
    a = Fraction(45 * k, 10)
    b = Fraction(25 * k, 10)
    c = Fraction(35 * k, 10)
    d = Fraction(55 * k, 10)

    # F = a - b + c - d = 0
    val_no_paren = a - b + c - d
    # a - (b + c - d) = 4k
    val_p1 = a - (b + c - d)
    # a - (b + c) - d = -7k
    val_p2 = a - (b + c) - d

    s_a = fmt_dec(a)
    s_b = fmt_dec(b)
    s_c = fmt_dec(c)
    s_d = fmt_dec(d)
    s_p1 = fmt_dec(val_p1)
    s_p2 = fmt_dec(val_p2)

    noidungcauhoi = (
        "Xét biểu thức số $F = %s - %s + %s - %s$. Xét tính đúng sai của các khẳng định sau:"
        % (s_a, s_b, s_c, s_d)
    )

    loigiai_nb_1 = (
        "Khi không có dấu ngoặc, thực hiện từ trái sang phải: $F = %s - %s + %s - %s = %s + %s - %s = %s - %s = 0$."
        % (s_a, s_b, s_c, s_d, fmt_dec(a - b), s_c, s_d, fmt_dec(a - b + c), s_d)
    )
    loigiai_th_1 = (
        "Ta có $%s - (%s + %s - %s) = %s - %s = %s$."
        % (s_a, s_b, s_c, s_d, s_a, fmt_dec(b + c - d), s_p1)
    )
    loigiai_vd_1 = (
        "Ta có $%s - (%s + %s) - %s = %s - %s - %s = %s$."
        % (s_a, s_b, s_c, s_d, s_a, fmt_dec(b + c), s_d, s_p2)
    )
    loigiai_vdc_1 = (
        "Các cách đặt một cặp dấu ngoặc $()$ hợp lệ cho biểu thức $F$ chỉ tạo ra các giá trị là $0$, $%s$ hoặc $%s$, nên không thể nhận được kết quả bằng $%d$."
        % (s_p1, s_p2, -3 * k)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Giá trị của biểu thức $F$ khi không có dấu ngoặc là $0$",
            "Giá trị của biểu thức $F$ khi không có dấu ngoặc là $%s$" % s_p1
        ])
        th_da_1 = random.choice([
            "\\True Nếu đặt một cặp dấu ngoặc thành $%s - (%s + %s - %s)$ thì giá trị biểu thức bằng $%s$" % (s_a, s_b, s_c, s_d, s_p1),
            "Nếu đặt một cặp dấu ngoặc thành $%s - (%s + %s - %s)$ thì giá trị biểu thức bằng $0$" % (s_a, s_b, s_c, s_d)
        ])
        vd_da_1 = random.choice([
            "\\True Nếu đặt một cặp dấu ngoặc thành $%s - (%s + %s) - %s$ thì giá trị biểu thức bằng $%s$" % (s_a, s_b, s_c, s_d, s_p2),
            "Nếu đặt một cặp dấu ngoặc thành $%s - (%s + %s) - %s$ thì giá trị biểu thức bằng $%s$" % (s_a, s_b, s_c, s_d, s_p1)
        ])
        vdc_da_1 = random.choice([
            "\\True Không có cách đặt một cặp dấu ngoặc $()$ nào vào biểu thức $F$ để nhận được kết quả bằng $%d$" % (-3 * k),
            "Có thể đặt một cặp dấu ngoặc $()$ vào biểu thức $F$ để nhận được kết quả bằng $%d$" % (-3 * k)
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
