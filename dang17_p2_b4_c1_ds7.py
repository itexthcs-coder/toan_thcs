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

def bt_dang17_p2_b4_c1_ds7(self):
    # Dạng 17: Quản lý chi tiêu mua sắm văn phòng phẩm (kèm bảng biểu tabular)
    p_book = Fraction(random.choice([125, 145, 165]), 10)
    d_book = Fraction(15, 10)
    p_pen = Fraction(random.choice([45, 55, 65]), 10)
    d_pen = Fraction(5, 10)

    n_book = random.choice([4, 6])
    n_pen = random.choice([4, 6])

    book_after = p_book - d_book
    pen_after = p_pen - d_pen
    total_cost = n_book * book_after + n_pen * pen_after
    change = 100 - total_cost

    s_pb = fmt_dec(p_book)
    s_db = fmt_dec(d_book)
    s_pp = fmt_dec(p_pen)
    s_dp = fmt_dec(d_pen)
    s_ba = fmt_dec(book_after)
    s_pa = fmt_dec(pen_after)
    s_tot = fmt_dec(total_cost)
    s_chg = fmt_dec(change)

    table_tex = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Mặt hàng} & \\textbf{Giá niêm yết (nghìn đồng)} & \\textbf{Mức giảm (nghìn đồng)} & \\textbf{Số lượng mua} \\\\ \n"
        "\\hline\n"
        "Quyển vở & $%s$ & $%s$ & $%d$ \\\\ \n"
        "\\hline\n"
        "Bút bi & $%s$ & $%s$ & $%d$ \\\\ \n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}"
        % (s_pb, s_db, n_book, s_pp, s_dp, n_pen)
    )

    noidungcauhoi = (
        "Nhân dịp khai giảng, một cửa hàng văn phòng phẩm áp dụng chương trình giảm giá theo bảng sau:%s Bạn Minh mua đủ số lượng vở và bút bi như trong bảng. Xét tính đúng sai của các khẳng định sau:"
        % table_tex
    )

    loigiai_nb_1 = (
        "Giá một quyển vở sau khi giảm là $%s - %s = %s$ (nghìn đồng)."
        % (s_pb, s_db, s_ba)
    )
    loigiai_th_1 = (
        "Biểu thức tính tổng số tiền Minh phải trả là $%d \\cdot (%s - %s) + %d \\cdot (%s - %s)$ (nghìn đồng)."
        % (n_book, s_pb, s_db, n_pen, s_pp, s_dp)
    )
    loigiai_vd_1 = (
        "Tổng số tiền Minh phải trả là $%d \\cdot %s + %d \\cdot %s = %s + %s = %s$ (nghìn đồng)."
        % (n_book, s_ba, n_pen, s_pa, fmt_dec(n_book * book_after), fmt_dec(n_pen * pen_after), s_tot)
    )
    loigiai_vdc_1 = (
        "Nếu Minh đưa cho thu ngân tờ $100$ nghìn đồng thì số tiền được trả lại là $100 - %s = %s$ (nghìn đồng)."
        % (s_tot, s_chg)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Giá một quyển vở sau khi giảm là $%s$ nghìn đồng" % s_ba,
            "Giá một quyển vở sau khi giảm là $%s$ nghìn đồng" % fmt_dec(p_book + d_book)
        ])
        th_da_1 = random.choice([
            "\\True Biểu thức tính tổng số tiền (nghìn đồng) Minh phải trả là $%d \\cdot (%s - %s) + %d \\cdot (%s - %s)$" % (n_book, s_pb, s_db, n_pen, s_pp, s_dp),
            "Biểu thức tính tổng số tiền (nghìn đồng) Minh phải trả là $%d \\cdot %s - %s + %d \\cdot %s - %s$" % (n_book, s_pb, s_db, n_pen, s_pp, s_dp)
        ])
        vd_da_1 = random.choice([
            "\\True Tổng số tiền Minh phải trả là $%s$ nghìn đồng" % s_tot,
            "Tổng số tiền Minh phải trả là $%s$ nghìn đồng" % fmt_dec(total_cost + 2)
        ])
        vdc_da_1 = random.choice([
            "\\True Nếu Minh đưa cho thu ngân tờ $100$ nghìn đồng thì được trả lại $%s$ nghìn đồng" % s_chg,
            "Nếu Minh đưa cho thu ngân tờ $100$ nghìn đồng thì được trả lại $%s$ nghìn đồng" % fmt_dec(change - 2)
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
