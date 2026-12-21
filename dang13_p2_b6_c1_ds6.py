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

def bt_dang13_p2_b6_c1_ds6(self):
    mode = random.choice(["base2", "base3"])
    if mode == "base2":
        # B = 2 + 2^2 + 2^3 + 2^4 = 30
        val = 2 + 4 + 8 + 16
        noidungcauhoi = "Cho tổng $B = 2 + 2^2 + 2^3 + 2^4$. Xét tính đúng, sai của các khẳng định sau:"
        list_nb_da_1 = [
            "\\True Giá trị của bốn lũy thừa trong $B$ lần lượt là $2; 4; 8; 16$",
            "Giá trị của $2^4$ bằng $8$",
        ]
        loigiai_nb_1 = "Ta có $2^1 = 2; 2^2 = 4; 2^3 = 8; 2^4 = 16$."
        list_th_da_1 = [
            "\\True Giá trị của tổng $B$ bằng $30$",
            "Giá trị của tổng $B$ bằng $32$",
        ]
        loigiai_th_1 = "Ta có $B = 2 + 4 + 8 + 16 = 30$."
        list_vd_da_1 = [
            "\\True Nhóm hai số hạng liên tiếp: $B = (2 + 2^2) + (2^3 + 2^4) = 2(1 + 2) + 2^3(1 + 2) = 3 \\cdot (2 + 2^3)$, suy ra $B$ chia hết cho $3$",
            "Tổng $B$ không chia hết cho $3$",
        ]
        loigiai_vd_1 = "Ta thấy $B = 30 = 3 \\cdot 10 \\vdots 3$, hoặc nhóm thừa số chung thấy $B = 3 \\cdot (2 + 2^3) \\vdots 3$."
        list_vdc_da_1 = [
            "\\True Nếu cộng thêm $2$ vào $B$ thì thu được $B + 2 = 32 = 2^5$",
            "Tổng $B$ chia hết cho $4$",
        ]
        loigiai_vdc_1 = "Ta có $B + 2 = 30 + 2 = 32 = 2^5$; còn $30$ chia $4$ dư $2$ nên $B$ không chia hết cho $4$."
    else:
        # B = 3 + 3^2 + 3^3 + 3^4 = 120
        val = 3 + 9 + 27 + 81
        noidungcauhoi = "Cho tổng $B = 3 + 3^2 + 3^3 + 3^4$. Xét tính đúng, sai của các khẳng định sau:"
        list_nb_da_1 = [
            "\\True Giá trị của bốn số hạng trong $B$ lần lượt là $3; 9; 27; 81$",
            "Giá trị của $3^4$ bằng $64$",
        ]
        loigiai_nb_1 = "Ta có $3^1 = 3; 3^2 = 9; 3^3 = 27; 3^4 = 81$."
        list_th_da_1 = [
            "\\True Giá trị của tổng $B$ bằng $120$",
            "Giá trị của tổng $B$ bằng $117$",
        ]
        loigiai_th_1 = "Ta có $B = 3 + 9 + 27 + 81 = 120$."
        list_vd_da_1 = [
            "\\True Nhóm hai số hạng liên tiếp: $B = 3(1 + 3) + 3^3(1 + 3) = 4 \\cdot (3 + 3^3)$, suy ra $B$ chia hết cho $4$",
            "Tổng $B$ không chia hết cho $4$",
        ]
        loigiai_vd_1 = "Ta thấy $B = 120 = 4 \\cdot 30 \\vdots 4$ (hoặc nhóm được $4$ làm thừa số chung)."
        list_vdc_da_1 = [
            "\\True Tổng $B$ chia hết cho cả $3$ và $10$",
            "Tổng $B$ chia hết cho $9$",
        ]
        loigiai_vdc_1 = "Ta có $B = 120 = 3 \\cdot 40 = 10 \\cdot 12$, nên $B$ chia hết cho $3$ và $10$ (còn $120 : 9$ dư $3$)."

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
