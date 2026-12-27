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


def bt_dang11_p3_b2_c6_ds6(self):
    # Dạng 11: So sánh bốn hỗn số dương cùng phần nguyên và đổi hỗn số lớn nhất/nhỏ nhất sang số thập phân
    q = random.randint(2, 8)
    pool = [
        (1, 2), (3, 4), (1, 4), (3, 5), (4, 5),
        (7, 10), (9, 10), (11, 20), (13, 20), (17, 20),
        (19, 20), (7, 20), (12, 25), (18, 25), (21, 25), (24, 25)
    ]
    chosen = []
    seen_f = set()
    random.shuffle(pool)
    for r, b in pool:
        fr = Fraction(r, b)
        if fr not in seen_f:
            seen_f.add(fr)
            chosen.append((r, b))
        if len(chosen) == 4:
            break

    ask_type = random.choice(['lớn nhất', 'nhỏ nhất'])
    sorted_ch = sorted(chosen, key=lambda x: Fraction(x[0], x[1]))
    target = sorted_ch[-1] if ask_type == 'lớn nhất' else sorted_ch[0]

    val_frac = Fraction(q * target[1] + target[0], target[1])
    num100 = target[0] * (100 // target[1])
    dec_val = Decimal(val_frac.numerator) / Decimal(val_frac.denominator)
    s = format(dec_val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    kq_str = s.replace('.', ',')

    disp_str = '; '.join(['%s\\dfrac{%s}{%s}' % (q, r, b) for r, b in chosen])
    comp_parts = '; '.join(['\\dfrac{%s}{%s} = \\dfrac{%s}{100}' % (r, b, r * (100 // b)) for r, b in chosen])

    noidungcauhoi = ('''Trong bốn hỗn số dương $%s$, hỗn số %s được viết dưới dạng số thập phân (dùng dấu phẩy) bằng bao nhiêu?''' % (disp_str, ask_type))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Bốn hỗn số có cùng phần nguyên là $%s$ nên ta so sánh các phần phân số bằng cách quy đồng về mẫu chung $100$:\\\\
$%s$.\\\\
Suy ra hỗn số %s là $%s\\dfrac{%s}{%s}$.\\\\
Đổi sang số thập phân: $%s\\dfrac{%s}{%s} = %s + \\dfrac{%s}{100} = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (q, comp_parts,
                  ask_type, q, target[0], target[1],
                  q, target[0], target[1], q, num100, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
