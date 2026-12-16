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
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def bt_dang19_p2_b1_c9_hh7(self):
    # Dạng 19 (Ứng dụng thực tế): Đo khoảng cách giữa ba trạm quan sát M, N, P trên mặt hồ
    ang_M = random.choice([45, 50, 55])
    ang_N = random.choice([62, 68, 72])
    ang_P = 180 - ang_M - ang_N
    # Kiểm tra chắc chắn P là một giá trị cụ thể khác ang_M, ang_N
    if ang_P in (ang_M, ang_N):
        ang_N = 64
        ang_P = 180 - ang_M - ang_N
    angs = [('M', 'NP', ang_M), ('N', 'MP', ang_N), ('P', 'MN', ang_P)]
    s_angs = sorted(angs, key=lambda it: it[2])  # nhỏ -> lớn
    noidungcauhoi = ('Ba trạm quan trắc $M, N, P$ lập thành một tam giác trên mặt hồ. Biết góc nhìn từ trạm $M$ bằng $\\widehat{M} = %s^{\\circ}$ và từ trạm $N$ bằng $\\widehat{N} = %s^{\\circ}$. Xét các khẳng định sau:' % (ang_M, ang_N))

    nb_da_1_d = '\\True Góc tạo bởi hai hướng nhìn tại trạm $P$ là $\\widehat{P} = %s^{\\circ}$' % ang_P
    nb_da_1_s = 'Góc tạo bởi hai hướng nhìn tại trạm $P$ là $\\widehat{P} = %s^{\\circ}$' % (ang_P + 8)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Ta có $\\widehat{P} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.' % (ang_M, ang_N, ang_P))

    th_da_1_d = '\\True Khoảng cách giữa trạm $M$ và $P$ lớn hơn khoảng cách giữa trạm $N$ và $P$'
    th_da_1_s = 'Khoảng cách giữa trạm $N$ và $P$ lớn hơn khoảng cách giữa trạm $M$ và $P$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Vì $\\widehat{N} = %s^{\\circ} > \\widehat{M} = %s^{\\circ}$ nên cạnh đối diện tương ứng thoả mãn $MP > NP$.' % (ang_N, ang_M))

    vd_da_1_d = '\\True Khoảng cách dài nhất là đoạn $%s$' % s_angs[2][1]
    vd_da_1_s = 'Khoảng cách dài nhất là đoạn $%s$' % s_angs[0][1]
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Góc lớn nhất là $\\widehat{%s} = %s^{\\circ}$ nên cạnh đối diện $%s$ là khoảng cách lớn nhất.' % (s_angs[2][0], s_angs[2][2], s_angs[2][1]))

    vdc_da_1_d = '\\True Sắp xếp ba khoảng cách từ ngắn đến dài ta được $%s < %s < %s$' % (s_angs[0][1], s_angs[1][1], s_angs[2][1])
    vdc_da_1_s = 'Sắp xếp ba khoảng cách từ ngắn đến dài ta được $%s < %s < %s$' % (s_angs[1][1], s_angs[0][1], s_angs[2][1])
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Vì $\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$) nên $%s < %s < %s$.' % (s_angs[0][0], s_angs[1][0], s_angs[2][0], s_angs[0][2], s_angs[1][2], s_angs[2][2], s_angs[0][1], s_angs[1][1], s_angs[2][1]))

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
