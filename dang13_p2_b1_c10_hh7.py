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

def bt_dang13_p2_b1_c10_hh7(self):
    d = random.randint(4, 9)
    a = d + 2
    b = d
    c = d - 2
    edge_sum = 12 * d
    v_hlp = d ** 3
    v_hhcn = a * b * c
    stp_hlp = 6 * d * d
    stp_hhcn = 2 * (a * b + b * c + c * a)
    sxq_hhcn = 2 * (a + b) * c
    noidungcauhoi = ('Một hình hộp chữ nhật có kích thước $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$ và một hình lập phương có cùng tổng độ dài $12$ cạnh với hình hộp chữ nhật đó.' % (str(a), str(b), str(c)))
    list_1 = ['\\True Độ dài mỗi cạnh của hình lập phương bằng $%s\\text{ cm}$' % str(d), 'Độ dài mỗi cạnh của hình lập phương bằng $%s\\text{ cm}$' % str(a)]
    lg_1 = 'Tổng độ dài $12$ cạnh là $4(%s + %s + %s) = %s\\text{ cm}$, suy ra cạnh hình lập phương là $\\dfrac{%s}{12} = %s\\text{ cm}$.' % (str(a), str(b), str(c), str(edge_sum), str(edge_sum), str(d))

    list_2 = ['\\True Thể tích hình lập phương lớn hơn thể tích hình hộp chữ nhật đúng $%s\\text{ cm}^3$' % str(v_hlp - v_hhcn), 'Hai hình có thể tích bằng nhau vì tổng độ dài các cạnh bằng nhau']
    lg_2 = 'Thể tích hình lập phương là $%s^3 = %s\\text{ cm}^3$, thể tích hình hộp chữ nhật là $%s \\cdot %s \\cdot %s = %s\\text{ cm}^3$; hiệu bằng $%s\\text{ cm}^3$.' % (str(d), str(v_hlp), str(a), str(b), str(c), str(v_hhcn), str(v_hlp - v_hhcn))

    list_3 = ['\\True Diện tích toàn phần của hình hộp chữ nhật bằng $%s\\text{ cm}^2$' % str(stp_hhcn), 'Hai hình có diện tích toàn phần bằng nhau']
    lg_3 = 'Diện tích toàn phần hình hộp chữ nhật là $2(%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) = %s\\text{ cm}^2$ (nhỏ hơn $%s\\text{ cm}^2$ của hình lập phương).' % (str(a), str(b), str(b), str(c), str(c), str(a), str(stp_hhcn), str(stp_hlp))

    list_4 = ['\\True Diện tích xung quanh hình hộp chữ nhật (chiều cao $%s\\text{ cm}$) bằng $%s\\text{ cm}^2$' % (str(c), str(sxq_hhcn)), 'Diện tích xung quanh của hình lập phương bằng $%s\\text{ cm}^2$' % str(stp_hlp)]
    lg_4 = 'Diện tích xung quanh hình hộp chữ nhật là $2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.' % (str(a), str(b), str(c), str(sxq_hhcn))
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
