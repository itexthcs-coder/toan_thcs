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

def bt_dang16_p1_b1_c5_hh6(self):
    # Dạng 16: Đếm số trục đối xứng của hình trên lưới ô vuông (TikZ)
    hinh = random.choice(['lech_z', 'binh_hanh_luoi', 'mui_ten_luoi', 'chu_t_luoi', 'thoi_luoi', 'chu_i_luoi'])
    grid_bg = (
        '\\draw[step=0.5cm, black!25, very thin] (0,0) grid (3,2.5);\n'
    )

    if hinh == 'lech_z':
        ans = 0
        shape = '\\draw[line width=1pt, fill=black!12] (0.5,1.5)--(1.5,1.5)--(1.5,0.5)--(2.5,0.5)--(2.5,1.0)--(2.0,1.0)--(2.0,2.0)--(0.5,2.0)--cycle;\n'
        loigiai = 'Hình trên lưới ô vuông không có đường thẳng nào chia hình thành hai phần chồng khít lên nhau khi gấp. Vậy hình có $0$ trục đối xứng.'
    elif hinh == 'binh_hanh_luoi':
        ans = 0
        shape = '\\draw[line width=1pt, fill=black!12] (0.5,0.5)--(2.0,0.5)--(2.5,2.0)--(1.0,2.0)--cycle;\n'
        loigiai = 'Hình trên lưới ô vuông là hình bình hành có cạnh đáy $3$ ô và cạnh bên nghiêng (khác hình thoi, không có góc vuông) nên không có trục đối xứng ($0$ trục).'
    elif hinh == 'mui_ten_luoi':
        ans = 1
        shape = '\\draw[line width=1pt, fill=black!12] (0.5,1.0)--(1.5,1.0)--(1.5,0.5)--(2.5,1.25)--(1.5,2.0)--(1.5,1.5)--(0.5,1.5)--cycle;\n'
        loigiai = 'Hình mũi tên ngang có đúng $1$ trục đối xứng là đường thẳng nằm ngang đi qua giữa thân và đỉnh nhọn của mũi tên.'
    elif hinh == 'chu_t_luoi':
        ans = 1
        shape = '\\draw[line width=1pt, fill=black!12] (0.5,2.0)--(2.5,2.0)--(2.5,1.5)--(1.75,1.5)--(1.75,0.5)--(1.25,0.5)--(1.25,1.5)--(0.5,1.5)--cycle;\n'
        loigiai = 'Hình chữ $T$ trên lưới ô vuông có đúng $1$ trục đối xứng thẳng đứng đi qua chính giữa thanh dọc và chia thanh ngang thành hai phần bằng nhau.'
    elif hinh == 'thoi_luoi':
        ans = 2
        shape = '\\draw[line width=1pt, fill=black!12] (1.5,0.25)--(2.75,1.25)--(1.5,2.25)--(0.25,1.25)--cycle;\n'
        loigiai = 'Hình thoi trên lưới ô vuông (đường chéo ngang dài $5$ ô, đường chéo dọc dài $4$ ô nên không phải hình vuông) có đúng $2$ trục đối xứng là hai đường chéo của nó.'
    else:
        ans = 2
        shape = '\\draw[line width=1pt, fill=black!12] (0.5,0.5)--(2.5,0.5)--(2.5,1.0)--(1.75,1.0)--(1.75,1.5)--(2.5,1.5)--(2.5,2.0)--(0.5,2.0)--(0.5,1.5)--(1.25,1.5)--(1.25,1.0)--(0.5,1.0)--cycle;\n'
        loigiai = 'Hình trên lưới ô vuông có $2$ trục đối xứng: một trục thẳng đứng và một trục nằm ngang đi qua tâm đối xứng chính giữa của hình.'

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        + grid_bg + shape +
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Quan sát hình vẽ trên lưới ô vuông dưới đây và cho biết hình đó có bao nhiêu trục đối xứng?\n%s' % (tikz))

    da = '$%s$' % (ans)
    pool = [x for x in [0, 1, 2, 3, 4] if x != ans]
    w = random.sample(pool, 3)
    das1, das2, das3 = '$%s$' % (w[0]), '$%s$' % (w[1]), '$%s$' % (w[2])

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
