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


def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang19_p2_b1_c4_hh6(self):
    c_cm = random.choice([40, 50])
    # San nha kich thuoc L x W (m) chia het cho c_m = c_cm / 100
    if c_cm == 40:
        nx = random.choice([10, 15, 20])  # so vien theo chieu dai -> 4m, 6m, 8m
        ny = random.choice([5, 10])       # so vien theo chieu rong -> 2m, 4m
    else:
        nx = random.choice([8, 10, 12, 14])  # 4m, 5m, 6m, 7m
        ny = random.choice([6, 8])           # 3m, 4m

    L_cm = nx * c_cm
    W_cm = ny * c_cm
    L_m = L_cm // 100
    W_m = W_cm // 100
    so_vien = nx * ny
    dt_san_m2 = L_m * W_m
    dt_vien_cm2 = c_cm * c_cm

    noidungcauhoi = ('Một nền nhà hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$ được lát kín bằng các viên gạch hình vuông có cạnh $%s\\text{ cm}$ (coi mạch vữa không đáng kể). Xét tính đúng, sai của các khẳng định sau:' % (L_m, W_m, c_cm))

    l1 = [
        '\\True Diện tích của nền nhà bằng $%s\\text{ m}^2$' % (dt_san_m2),
        'Chu vi của nền nhà bằng $%s\\text{ m}$' % (dt_san_m2 + 1)
    ]
    lg1 = ('Diện tích nền nhà là $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$ (chu vi nền nhà là $2 \\cdot (%s + %s) = %s\\text{ m}$).' % (L_m, W_m, dt_san_m2, L_m, W_m, 2 * (L_m + W_m)))

    l2 = [
        '\\True Diện tích mỗi viên gạch hình vuông bằng $%s\\text{ cm}^2$' % (dt_vien_cm2),
        'Chu vi mỗi viên gạch hình vuông bằng $%s\\text{ cm}$' % (2 * c_cm)
    ]
    lg2 = ('Mỗi viên gạch hình vuông cạnh $%s\\text{ cm}$ có diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$ và chu vi là $4 \\cdot %s = %s\\text{ (cm)}$.' % (c_cm, c_cm, c_cm, dt_vien_cm2, c_cm, 4 * c_cm))

    l3 = [
        '\\True Cần tất cả $%s$ viên gạch để lát kín nền nhà đó' % (so_vien),
        'Cần tất cả $%s$ viên gạch để lát kín nền nhà đó' % (so_vien // 2)
    ]
    lg3 = ('Đổi $%s\\text{ m} = %s\\text{ cm}$, $%s\\text{ m} = %s\\text{ cm}$. Số viên gạch theo chiều dài là $%s : %s = %s$ viên, theo chiều rộng là $%s : %s = %s$ viên. Tổng số viên gạch là $%s \\cdot %s = %s$ viên.' % (L_m, L_cm, W_m, W_cm, L_cm, c_cm, nx, W_cm, c_cm, ny, nx, ny, so_vien))

    l4 = [
        '\\True Nếu dùng gạch hình lục giác đều đặt khít quanh một điểm chung trên nền nhà phẳng thì tại điểm đó ghép vừa khít đúng $3$ viên gạch vì $3 \\cdot 120^\\circ = 360^\\circ$',
        'Có thể ghép vừa khít $4$ viên gạch hình lục giác đều chung một đỉnh trên nền phẳng'
    ]
    lg4 = ('Mỗi góc của gạch hình lục giác đều bằng $120^\\circ$, nên tại một điểm chung trên mặt phẳng ghép vừa khít $360^\\circ : 120^\\circ = 3$ viên gạch.')

    while True:
        a1 = random.choice(l1)
        a2 = random.choice(l2)
        a3 = random.choice(l3)
        a4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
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
