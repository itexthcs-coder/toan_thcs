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

def bt_dang16_p3_b1_c6_ds6(self):
    # Dạng 16: Bài toán thực tế vòi nước chảy vào bể có dung tích V lít, tìm thể tích nước còn thiếu
    T_full = random.choice([30, 40, 45, 48, 60])
    t = random.choice([10, 12, 15, 18, 20, 24, 25])
    while t >= T_full:
        t = 12
    f_done = Fraction(t, T_full)
    f_rem = Fraction(T_full - t, T_full)
    # V chia het cho T_full va <= 600 lit
    v_mul = random.choice([4, 5, 6, 8, 10, 12])
    V_lit = T_full * v_mul
    rem_lit = (T_full - t) * v_mul
    kq_str = str(rem_lit)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!15] (0,0) rectangle (3.4,0.85);\n'
        '\\draw[line width=1.1pt] (0,2.1)--(0,0)--(3.4,0)--(3.4,2.1);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.85)--(3.4,0.85);\n'
        '\\node at (1.7,0.42) {Đã chảy $%s$ phút};\n'
        '\\node at (1.7,1.48) {Còn trống};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (t)
    )

    noidungcauhoi = ('Một bể chứa nước dung tích $%s$ lít ban đầu không có nước. Mở một vòi nước chảy đều vào bể thì sau $%s$ phút bể đầy. Nếu chỉ mở vòi nước chảy trong $%s$ phút rồi khóa lại (như hình minh họa), thì còn phải bơm thêm bao nhiêu lít nước nữa mới đầy bể?\n%s' % (V_lit, T_full, t, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = ('Sau $%s$ phút, lượng nước đã chảy vào bể chiếm phân số tối giản là:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (bể).\\\\Phần bể còn trống cần bơm thêm chiếm: $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (bể) (ứng với $%s - %s = %s$ phút chảy).\\\\Số lít nước còn phải bơm thêm là: $\\dfrac{%s}{%s} \\cdot %s = %s$ (lít).\\\\Vậy đáp án là $%s$.' % (t, t, T_full, f_done.numerator, f_done.denominator, f_done.numerator, f_done.denominator, f_rem.numerator, f_rem.denominator, T_full, t, T_full - t, f_rem.numerator, f_rem.denominator, V_lit, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
