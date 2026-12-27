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


def bt_dang9_p3_b2_c6_ds6(self):
    # Dạng 9: So sánh 4 phân số dương bằng phần bù tới 1 (hoặc phần hơn 1) và tính tổng tử + mẫu của phân số lớn nhất/nhỏ nhất
    mode = random.choice(['less1', 'more1'])
    ms = sorted(random.sample([15, 21, 28, 34, 41, 47, 53, 62, 71, 83], 4))
    ask_type = random.choice(['lớn nhất', 'nhỏ nhất'])

    if mode == 'less1':
        cands = [(m - 1, m) for m in ms]
        target = cands[-1] if ask_type == 'lớn nhất' else cands[0]
        comp_txt = ('''So sánh phần bù tới $1$ của mỗi phân số: $1 - \\dfrac{%s}{%s} = \\dfrac{1}{%s}$; $1 - \\dfrac{%s}{%s} = \\dfrac{1}{%s}$; $1 - \\dfrac{%s}{%s} = \\dfrac{1}{%s}$; $1 - \\dfrac{%s}{%s} = \\dfrac{1}{%s}$.\\\\
Vì $\\dfrac{1}{%s} > \\dfrac{1}{%s} > \\dfrac{1}{%s} > \\dfrac{1}{%s}$ nên phân số nào có phần bù lớn hơn thì phân số đó nhỏ hơn, suy ra:\\\\
$\\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s} < \\dfrac{%s}{%s}$.\\\\
''' % (
            cands[0][0], cands[0][1], cands[0][1],
            cands[1][0], cands[1][1], cands[1][1],
            cands[2][0], cands[2][1], cands[2][1],
            cands[3][0], cands[3][1], cands[3][1],
            ms[0], ms[1], ms[2], ms[3],
            cands[0][0], cands[0][1], cands[1][0], cands[1][1], cands[2][0], cands[2][1], cands[3][0], cands[3][1]
        ))
    else:
        cands = [(m + 1, m) for m in ms]
        target = cands[0] if ask_type == 'lớn nhất' else cands[-1]
        comp_txt = ('''Viết các phân số dưới dạng hỗn số dương: $\\dfrac{%s}{%s} = 1\\dfrac{1}{%s}$; $\\dfrac{%s}{%s} = 1\\dfrac{1}{%s}$; $\\dfrac{%s}{%s} = 1\\dfrac{1}{%s}$; $\\dfrac{%s}{%s} = 1\\dfrac{1}{%s}$.\\\\
Vì $\\dfrac{1}{%s} > \\dfrac{1}{%s} > \\dfrac{1}{%s} > \\dfrac{1}{%s}$ nên:\\\\
$\\dfrac{%s}{%s} > \\dfrac{%s}{%s} > \\dfrac{%s}{%s} > \\dfrac{%s}{%s}$.\\\\
''' % (
            cands[0][0], cands[0][1], cands[0][1],
            cands[1][0], cands[1][1], cands[1][1],
            cands[2][0], cands[2][1], cands[2][1],
            cands[3][0], cands[3][1], cands[3][1],
            ms[0], ms[1], ms[2], ms[3],
            cands[0][0], cands[0][1], cands[1][0], cands[1][1], cands[2][0], cands[2][1], cands[3][0], cands[3][1]
        ))

    disp = cands[:]
    random.shuffle(disp)
    disp_str = '; '.join(['\\dfrac{%s}{%s}' % (a, b) for a, b in disp])
    S = target[0] + target[1]
    kq_str = str(S)

    noidungcauhoi = ('''Trong bốn phân số $%s$, phân số %s có tổng của tử số và mẫu số bằng bao nhiêu?''' % (disp_str, ask_type))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''%sDo đó phân số %s là $\\dfrac{%s}{%s}$.\\\\
Tổng của tử số và mẫu số của phân số này là: $%s + %s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (comp_txt, ask_type, target[0], target[1], target[0], target[1], kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
