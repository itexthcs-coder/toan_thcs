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

def bt_dang18_p3_b1_c6_ds6(self):
    # Dạng 18: Bài toán thực tế đọc bản vẽ tỉ lệ kiến trúc theo hai phân số bằng nhau (TikZ)
    # Ty le 1 : scale_k (scale_k in {200, 250, 400, 500})
    scale_k = random.choice([200, 250, 400, 500])
    l_real_m = random.choice([10, 12, 16, 20, 24])
    # l_draw_cm = (l_real_m * 100) / scale_k -> muon l_draw_cm nguyen hoac thap phan <= 9,99:
    if scale_k == 200:
        l_real_m = random.choice([8, 10, 12, 14, 16])
        l2_real_m = random.choice([18, 22, 26, 30])
    elif scale_k == 250:
        l_real_m = random.choice([10, 15, 20])
        l2_real_m = random.choice([25, 30, 35, 40])
    elif scale_k == 400:
        l_real_m = random.choice([12, 16, 20, 24])
        l2_real_m = random.choice([28, 32, 36, 40])
    else:
        l_real_m = random.choice([10, 15, 20, 25])
        l2_real_m = random.choice([30, 35, 40, 45])

    l1_draw_cm = (l_real_m * 100) // scale_k
    l2_draw_cm = (l2_real_m * 100) // scale_k
    kq_str = str(l2_draw_cm)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.1pt] (0,0) rectangle (4.2,1.2);\n'
        '\\draw[<->, thin] (0,1.5)--(4.2,1.5) node[midway, above] {Bản vẽ: $%s\\text{ cm}$ (thực tế: $%s\\text{ m}$)};\n'
        '\\node at (2.1,0.6) {Phòng học};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (l1_draw_cm, l_real_m)
    )

    noidungcauhoi = ('Trên bản vẽ kiến trúc của một ngôi trường, phòng học có chiều dài thực tế $%s\\text{ m}$ được vẽ bằng đoạn thẳng dài $%s\\text{ cm}$ (như hình minh họa). Với cùng tỉ lệ bản vẽ đó (tức phân số $\\dfrac{\\text{độ dài trên bản vẽ}}{\\text{độ dài thực tế}}$ không đổi), một hành lang dài $%s\\text{ m}$ trong thực tế sẽ dài bao nhiêu xăng-ti-mét trên bản vẽ?\n%s' % (l_real_m, l1_draw_cm, l2_real_m, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    l1_cm = l_real_m * 100
    l2_cm = l2_real_m * 100
    loigiai = ('Đổi đơn vị: $%s\\text{ m} = %s\\text{ cm}$ và $%s\\text{ m} = %s\\text{ cm}$.\\\\Tỉ lệ bản vẽ dưới dạng phân số tối giản là: $\\dfrac{%s}{%s} = \\dfrac{1}{%s}$.\\\\Gọi độ dài hành lang trên bản vẽ là $x$ (cm), ta có: $\\dfrac{x}{%s} = \\dfrac{1}{%s} \\Rightarrow x = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\Vậy đáp án là $%s$.' % (l_real_m, l1_cm, l2_real_m, l2_cm, l1_draw_cm, l1_cm, scale_k, l2_cm, scale_k, l2_cm, scale_k, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
