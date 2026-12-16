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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D



def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 4))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def bt_dang6_p3_b1_c9_hh7(self):
    # Dạng 6: Cho số đo 3 góc (hoặc 2 góc) và tập hợp độ dài 3 cạnh thập phân (<= 4 ký tự) -> tìm độ dài cạnh chỉ định
    ang_A = random.choice([74, 82])
    ang_B = random.choice([56, 60])
    ang_C = 180 - ang_A - ang_B  # trong [38, 50] => A > B > C => BC > AC > AB
    s1, s2, s3 = random.choice([
        (Decimal('3.2'), Decimal('4.5'), Decimal('5.4')),
        (Decimal('4.1'), Decimal('5.3'), Decimal('6.2')),
        (Decimal('2.8'), Decimal('3.9'), Decimal('4.7')),
    ])
    ask_side = random.choice(['AB', 'AC', 'BC'])
    if ask_side == 'AB':
        ans = s1
        opp_ang = '\\widehat{C} = %s^{\\circ}' % ang_C
        rank = 'nhỏ nhất'
    elif ask_side == 'AC':
        ans = s2
        opp_ang = '\\widehat{B} = %s^{\\circ}' % ang_B
        rank = 'đứng thứ hai'
    else:
        ans = s3
        opp_ang = '\\widehat{A} = %s^{\\circ}' % ang_A
        rank = 'lớn nhất'
    kq_str = fmt_num(ans)
    noidungcauhoi = ('Cho $\\Delta ABC$ có $\\widehat{A} = %s^{\\circ}$ và $\\widehat{B} = %s^{\\circ}$. Biết độ dài ba cạnh của tam giác đó (không theo thứ tự) là $%s\\text{ cm}$; $%s\\text{ cm}$ và $%s\\text{ cm}$. Độ dài cạnh $%s$ bằng bao nhiêu $\\text{cm}$?'
                     % (ang_A, ang_B, fmt_num(s3), fmt_num(s1), fmt_num(s2), ask_side))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Ta có $\\widehat{C} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$, suy ra $\\widehat{C} < \\widehat{B} < \\widehat{A}$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$).\\\\\n'
               'Do đó $AB < AC < BC$. Đối chiếu với $%s < %s < %s$, cạnh $%s$ đối diện $%s$ (%s) nên $%s = %s\\text{ cm}$.'
               % (ang_A, ang_B, ang_C, ang_C, ang_B, ang_A, fmt_num(s1), fmt_num(s2), fmt_num(s3), ask_side, opp_ang, rank, ask_side, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
