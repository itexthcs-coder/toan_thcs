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

def bt_dang15_p1_b1_c5_hh6(self):
    # Dạng 15: Nhận biết số trục đối xứng của đa giác đều và ngôi sao đều qua hình vẽ (TikZ)
    hinh = random.choice(['sao_5', 'sao_6', 'chu_thap_4', 'bat_giac'])

    if hinh == 'sao_5':
        ans = 5
        wrongs = [1, 2, 10]
        ten = 'hình ngôi sao năm cánh đều'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (90:1.8)--(126:0.7)--(162:1.8)--(198:0.7)--(234:1.8)--(270:0.7)--(306:1.8)--(342:0.7)--(18:1.8)--(54:0.7)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Hình ngôi sao năm cánh đều có $5$ trục đối xứng là $5$ đường thẳng đi qua mỗi đỉnh nhọn ngoài cùng và đỉnh lõm đối diện tương ứng.'
        )
    elif hinh == 'sao_6':
        ans = 6
        wrongs = [3, 4, 12]
        ten = 'hình ngôi sao sáu cánh đều'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (90:1.8)--(210:1.8)--(330:1.8)--cycle;\n'
            '\\draw[line width=1pt] (270:1.8)--(30:1.8)--(150:1.8)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Hình ngôi sao sáu cánh đều có $6$ trục đối xứng: $3$ đường thẳng đi qua từng cặp đỉnh nhọn đối diện và $3$ đường thẳng đi qua từng cặp điểm lõm đối diện.'
        )
    elif hinh == 'chu_thap_4':
        ans = 4
        wrongs = [2, 6, 8]
        ten = 'hình chữ thập có bốn nhánh bằng nhau và vuông góc nhau'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (-0.6,1.8)--(0.6,1.8)--(0.6,0.6)--(1.8,0.6)--(1.8,-0.6)--(0.6,-0.6)--(0.6,-1.8)--(-0.6,-1.8)--(-0.6,-0.6)--(-1.8,-0.6)--(-1.8,0.6)--(-0.6,0.6)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Hình chữ thập đều có $4$ trục đối xứng: $1$ trục thẳng đứng, $1$ trục nằm ngang và $2$ đường phân giác của các góc vuông giữa hai nhánh kề nhau (hai đường chéo).'
        )
    else:
        ans = 8
        wrongs = [4, 6, 16]
        ten = 'hình bát giác đều (tám cạnh bằng nhau và tám góc bằng nhau)'
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (22.5:1.7)--(67.5:1.7)--(112.5:1.7)--(157.5:1.7)--(202.5:1.7)--(247.5:1.7)--(292.5:1.7)--(337.5:1.7)--cycle;\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Hình bát giác đều có $8$ trục đối xứng: $4$ đường thẳng đi qua các cặp đỉnh đối diện và $4$ đường thẳng đi qua trung điểm các cặp cạnh đối diện.'
        )

    noidungcauhoi = ('Quan sát %s dưới đây. Hình đó có bao nhiêu trục đối xứng?\n%s' % (ten, tikz))
    da = '$%s$' % (ans)
    das1, das2, das3 = '$%s$' % (wrongs[0]), '$%s$' % (wrongs[1]), '$%s$' % (wrongs[2])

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
