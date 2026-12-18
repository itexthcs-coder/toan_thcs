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
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang15_p2_b2_c10_hh7(self):
    a_cn = random.randint(6, 10)
    b_cn = random.randint(3, 6)
    triples = [(5, 12, 13), (6, 8, 10)]
    t1, t2, t3 = random.choice(triples)
    h = random.randint(10, 20)
    v_cn = a_cn * b_cn * h
    s_tri = (t1 * t2) // 2
    v_tri = s_tri * h
    sxq_cn = 2 * (a_cn + b_cn) * h
    sxq_tri = (t1 + t2 + t3) * h
    if v_tri > v_cn:
        v_cmp_true = 'Thể tích hình lăng trụ đứng tam giác lớn hơn thể tích hình hộp chữ nhật là $%s\\text{ cm}^3$' % str(v_tri - v_cn)
        v_cmp_false = 'Thể tích hình hộp chữ nhật lớn hơn thể tích hình lăng trụ đứng tam giác'
        v_cmp_lg = 'Ta có $V_{\\text{lt}} = %s\\text{ cm}^3 > V_{\\text{hh}} = %s\\text{ cm}^3$, hơn nhau $%s\\text{ cm}^3$.' % (str(v_tri), str(v_cn), str(v_tri - v_cn))
    elif v_tri < v_cn:
        v_cmp_true = 'Thể tích hình hộp chữ nhật lớn hơn thể tích hình lăng trụ đứng tam giác là $%s\\text{ cm}^3$' % str(v_cn - v_tri)
        v_cmp_false = 'Thể tích hình lăng trụ đứng tam giác lớn hơn thể tích hình hộp chữ nhật'
        v_cmp_lg = 'Ta có $V_{\\text{hh}} = %s\\text{ cm}^3 > V_{\\text{lt}} = %s\\text{ cm}^3$, hơn nhau $%s\\text{ cm}^3$.' % (str(v_cn), str(v_tri), str(v_cn - v_tri))
    else:
        v_cmp_true = 'Thể tích hai hình bằng nhau, cùng bằng $%s\\text{ cm}^3$' % str(v_cn)
        v_cmp_false = 'Thể tích hai hình khác nhau'
        v_cmp_lg = 'Hai hình có cùng thể tích bằng $%s\\text{ cm}^3$.' % str(v_cn)
    noidungcauhoi = ('Cho hình hộp chữ nhật $(H_1)$ có kích thước đáy $%s\\text{ cm} \\times %s\\text{ cm}$ và hình lăng trụ đứng tam giác $(H_2)$ có đáy là tam giác vuông ba cạnh $%s\\text{ cm}, %s\\text{ cm}, %s\\text{ cm}$. Biết cả hai hình có cùng chiều cao $h = %s\\text{ cm}$.' % (str(a_cn), str(b_cn), str(t1), str(t2), str(t3), str(h)))
    list_1 = ['\\True Diện tích một đáy của $(H_1)$ là $%s\\text{ cm}^2$ và của $(H_2)$ là $%s\\text{ cm}^2$' % (str(a_cn * b_cn), str(s_tri)), 'Diện tích một đáy của $(H_2)$ bằng $%s\\text{ cm}^2$' % str(t1 * t2)]
    lg_1 = 'Diện tích đáy $(H_1)$ là $%s \\cdot %s = %s\\text{ cm}^2$; diện tích đáy $(H_2)$ là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (str(a_cn), str(b_cn), str(a_cn * b_cn), str(t1), str(t2), str(s_tri))

    list_2 = ['\\True ' + v_cmp_true, v_cmp_false]
    lg_2 = v_cmp_lg

    list_3 = ['\\True Diện tích xung quanh của $(H_2)$ bằng $%s\\text{ cm}^2$' % str(sxq_tri), 'Diện tích xung quanh của $(H_2)$ bằng $%s\\text{ cm}^2$' % str(sxq_cn)]
    lg_3 = 'Diện tích xung quanh của $(H_2)$ là $(%s + %s + %s) \\cdot %s = %s\\text{ cm}^2$ (còn của $(H_1)$ là $%s\\text{ cm}^2$).' % (str(t1), str(t2), str(t3), str(h), str(sxq_tri), str(sxq_cn))

    list_4 = ['\\True Số cạnh của $(H_1)$ nhiều hơn số cạnh của $(H_2)$ là $3$ cạnh', 'Hai hình có số cạnh bằng nhau']
    lg_4 = 'Hình hộp chữ nhật $(H_1)$ có $12$ cạnh, hình lăng trụ đứng tam giác $(H_2)$ có $9$ cạnh nên $(H_1)$ nhiều hơn $3$ cạnh.' 
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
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
