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

def bt_dang20_p2_b1_c4_hh6(self):
    a = random.choice([40, 50, 60, 70])
    b = random.choice([25, 50])
    m_kv = random.randint(3, 6)
    gia = random.choice([20, 25, 30])
    if a == 50:
        n_bb = random.choice([4, 6, 8, 10])
    elif a in (40, 60):
        n_bb = random.choice([5, 10])
    else:
        n_bb = 10
    cv_bb = 3 * a
    cv_kv = 4 * b
    tong_cm = n_bb * cv_bb + m_kv * cv_kv
    tong_m = tong_cm // 100
    tien = tong_m * gia

    noidungcauhoi = ('Một xưởng cơ khí làm $%s$ khung viền biển báo giao thông có dạng hình tam giác đều cạnh $%s\\text{ cm}$ và $%s$ khung viền hình vuông cạnh $%s\\text{ cm}$ bằng thanh nhôm. Biết giá mỗi mét thanh nhôm là $%s\\,000$ đồng. Xét tính đúng, sai của các khẳng định sau:' % (n_bb, a, m_kv, b, gia))

    l1 = [
        '\\True Chiều dài thanh nhôm làm viền một biển báo tam giác đều là $%s\\text{ cm}$' % (cv_bb),
        'Chiều dài thanh nhôm làm viền một biển báo tam giác đều là $%s\\text{ cm}$' % (4 * a)
    ]
    lg1 = ('Chu vi một biển báo hình tam giác đều cạnh $%s\\text{ cm}$ là $3 \\cdot %s = %s\\text{ (cm)}$.' % (a, a, cv_bb))

    l2 = [
        '\\True Tại mỗi góc của khung biển báo, hai thanh nhôm tạo thành một góc bằng $60^\\circ$',
        'Tại mỗi góc của khung biển báo tam giác đều, hai thanh nhôm tạo thành một góc bằng $90^\\circ$'
    ]
    lg2 = ('Mỗi góc của tam giác đều có số đo bằng $60^\\circ$.')

    l3 = [
        '\\True Tổng chiều dài thanh nhôm cần dùng cho tất cả các khung trên là $%s\\text{ m}$' % (tong_m),
        'Tổng chiều dài thanh nhôm cần dùng cho tất cả các khung trên là $%s\\text{ m}$' % (tong_m + 3)
    ]
    lg3 = ('Tổng chiều dài thanh nhôm là $%s \\cdot %s + %s \\cdot %s = %s + %s = %s\\text{ (cm)} = %s\\text{ m}$.' % (n_bb, cv_bb, m_kv, cv_kv, n_bb * cv_bb, m_kv * cv_kv, tong_cm, tong_m))

    l4 = [
        '\\True Tổng số tiền mua thanh nhôm để làm số khung trên là $%s\\,000$ đồng' % (tien),
        'Tổng số tiền mua thanh nhôm để làm số khung trên là $%s\\,000$ đồng' % (tien + gia)
    ]
    lg4 = ('Tổng số tiền mua thanh nhôm là $%s \\cdot %s\\,000 = %s\\,000$ (đồng).' % (tong_m, gia, tien))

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
