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

def bt_dang20_p2_b6_c1_ds6(self):
    a = random.randint(4, 9)
    dt = a ** 2
    tt = a ** 3
    a2 = 2 * a
    dt2 = a2 ** 2
    tt2 = a2 ** 3

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(2.5,0)--(2.5,2.5)--(0,2.5)--cycle;
\\draw[line width=1pt] (0,2.5)--(0.9,3.2)--(3.4,3.2)--(2.5,2.5) (3.4,3.2)--(3.4,0.7)--(2.5,0);
\\draw[line width=1pt, dashed] (0,0)--(0.9,0.7)--(3.4,0.7) (0.9,0.7)--(0.9,3.2);
\\node[below] at (1.25,0) {$%s\\text{ cm}$};
\\end{tikzpicture}
\\end{center}""" % str(a)

    noidungcauhoi = "Một khối gỗ hình lập phương có độ dài cạnh là $%s\\text{ cm}$ như hình vẽ: %s Xét tính đúng, sai của các phát biểu sau:" % (a, tikz)

    list_nb_da_1 = [
        "\\True Diện tích một mặt (hình vuông cạnh $%s\\text{ cm}$) bằng $%s^2 = %s\\text{ cm}^2$" % (a, a, dt),
        "Diện tích một mặt của khối gỗ bằng $%s \\cdot 2 = %s\\text{ cm}^2$" % (a, 2 * a),
    ]
    loigiai_nb_1 = "Diện tích hình vuông cạnh $%s\\text{ cm}$ là $%s^2 = %s\\text{ (cm}^2\\text{)}$." % (a, a, dt)

    list_th_da_1 = [
        "\\True Thể tích của khối gỗ hình lập phương bằng $%s^3 = %s\\text{ cm}^3$" % (a, tt),
        "Thể tích của khối gỗ hình lập phương bằng $%s \\cdot 3 = %s\\text{ cm}^3$" % (a, 3 * a),
    ]
    loigiai_th_1 = "Thể tích hình lập phương cạnh $%s\\text{ cm}$ là $%s^3 = %s \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$." % (a, a, a, a, a, tt)

    list_vd_da_1 = [
        "\\True Tổng diện tích tất cả $6$ mặt của khối gỗ bằng $6 \\cdot %s^2 = %s\\text{ cm}^2$" % (a, 6 * dt),
        "Tổng diện tích $6$ mặt của khối gỗ bằng $%s\\text{ cm}^2$" % (4 * dt),
    ]
    loigiai_vd_1 = "Hình lập phương có $6$ mặt bằng nhau nên diện tích toàn phần là $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$." % (dt, 6 * dt)

    list_vdc_da_1 = [
        "\\True Nếu tăng độ dài cạnh khối gỗ lên gấp đôi ($%s\\text{ cm}$) thì thể tích tăng gấp $2^3 = 8$ lần (bằng $%s\\text{ cm}^3$)" % (a2, fmt_int_space(tt2)),
        "Nếu tăng độ dài cạnh khối gỗ lên gấp đôi thì thể tích chỉ tăng gấp $2$ lần",
    ]
    loigiai_vdc_1 = "Khi cạnh tăng gấp đôi thành $%s\\text{ cm}$ thì thể tích mới là $(2 \\cdot %s)^3 = 2^3 \\cdot %s^3 = 8 \\cdot %s = %s\\text{ (cm}^3\\text{)}$, tăng gấp $8$ lần." % (a2, a, a, tt, fmt_int_space(tt2))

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
