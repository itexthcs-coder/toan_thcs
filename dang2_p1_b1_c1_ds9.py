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


def bt_dang2_p1_b1_c1_ds9(self):
    # Khai báo biến
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    vx, vy = random.choice([('x', 'y'), ('u', 'v')])
    nz = [i for i in range(-9, 10) if i != 0]

    def fmt_ax_by(a, b, c):
        if a == 0:
            part_a = '0%s' % vx
        elif a == 1:
            part_a = vx
        elif a == -1:
            part_a = '-%s' % vx
        else:
            part_a = '%s%s' % (a, vx)

        if b == 0:
            part_b = '+ 0%s' % vy
        else:
            sgn = '+' if b > 0 else '-'
            ab = abs(b)
            part_b = '%s %s%s' % (sgn, '' if ab == 1 else ab, vy)
        return '%s %s = %s' % (part_a, part_b, c)

    if dang == '1':
        c_sai = random.choice(nz)
        pt_khong_phai = '0%s + 0%s = %s' % (vx, vy, c_sai)

        b_dang1 = random.choice(nz)
        c_dang1 = random.choice(nz)
        pt_dung1 = fmt_ax_by(0, b_dang1, c_dang1)

        a_dang2 = random.choice(nz)
        c_dang2 = random.choice(nz)
        pt_dung2 = fmt_ax_by(a_dang2, 0, c_dang2)

        a_dang3 = random.choice(nz)
        b_dang3 = random.choice(nz)
        c_dang3 = random.choice(nz)
        pt_dung3 = fmt_ax_by(a_dang3, b_dang3, c_dang3)

        da = '$%s$' % pt_khong_phai
        s = ['$%s$' % pt_dung1, '$%s$' % pt_dung2, '$%s$' % pt_dung3]
        random.shuffle(s)
        das1, das2, das3 = s

        noidungcauhoi = ('Phương trình nào dưới đây KHÔNG phải là phương trình bậc nhất hai ẩn %s, %s?' % (vx, vy))

        da_d = '\\True ' + str(da)
        list_1 = [da_d, das1, das2, das3]
        random.shuffle(list_1)

        loigiai = ('Phương trình bậc nhất hai ẩn $%s$ và $%s$ là phương trình có dạng $a%s + b%s = c$, trong đó $a, b, c$ là các số đã biết ($a \\neq 0$ hoặc $b \\neq 0$).\\\\\n'
                   '- Phương trình $%s$ có $a = 0$ và $b = %s \\neq 0$ nên là phương trình bậc nhất hai ẩn.\\\\\n'
                   '- Phương trình $%s$ có $a = %s \\neq 0$ và $b = 0$ nên là phương trình bậc nhất hai ẩn.\\\\\n'
                   '- Phương trình $%s$ có $a = %s \\neq 0$ và $b = %s \\neq 0$ nên là phương trình bậc nhất hai ẩn.\\\\\n'
                   '- Phương trình $%s$ có cả hai hệ số $a = 0$ và $b = 0$ nên không phải là phương trình bậc nhất hai ẩn.'
                   % (vx, vy, vx, vy, pt_dung1, b_dang1, pt_dung2, a_dang2, pt_dung3, a_dang3, b_dang3, pt_khong_phai))
    else:
        a_ok = random.choice(nz)
        b_ok = random.choice(nz)
        c_ok = random.choice(nz)
        pt_ok = fmt_ax_by(a_ok, b_ok, c_ok)

        c1, c2, c3 = random.sample(nz, 3)
        b_quad = random.choice([i for i in range(2, 9)])
        a_quad = random.choice([i for i in range(2, 9)])
        pt_s1 = '0%s + 0%s = %s' % (vx, vy, c1)
        pt_s2 = '%s^2 + %s%s = %s' % (vx, b_quad, vy, c2)
        pt_s3 = '%s%s%s = %s' % (a_quad, vx, vy, c3)

        da = '$%s$' % pt_ok
        s = ['$%s$' % pt_s1, '$%s$' % pt_s2, '$%s$' % pt_s3]
        random.shuffle(s)
        das1, das2, das3 = s

        noidungcauhoi = ('Phương trình nào dưới đây là phương trình bậc nhất hai ẩn %s, %s?' % (vx, vy))

        da_d = '\\True ' + str(da)
        list_1 = [da_d, das1, das2, das3]
        random.shuffle(list_1)

        loigiai = ('Phương trình bậc nhất hai ẩn $%s$ và $%s$ là phương trình có dạng $a%s + b%s = c$, trong đó $a, b, c$ là các số đã biết ($a \\neq 0$ hoặc $b \\neq 0$).\\\\\n'
                   '- Phương trình $%s$ có $a = %s \\neq 0$ và $b = %s \\neq 0$ nên là phương trình bậc nhất hai ẩn.\\\\\n'
                   '- Phương trình $%s$ có $a = 0$ và $b = 0$ nên không phải phương trình bậc nhất hai ẩn.\\\\\n'
                   '- Phương trình $%s$ chứa $%s^2$ (bậc $2$) và $%s$ chứa tích $%s%s$ (bậc $2$) nên không phải phương trình bậc nhất hai ẩn.'
                   % (vx, vy, vx, vy, pt_ok, a_ok, b_ok, pt_s1, pt_s2, vx, pt_s3, vx, vy))
    
    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
