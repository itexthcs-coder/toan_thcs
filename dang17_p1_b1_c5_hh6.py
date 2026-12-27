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

def bt_dang17_p1_b1_c5_hh6(self):
    # Dạng 17: Hoàn thiện hình thu được khi gấp đôi tờ giấy và cắt theo đường vẽ (TikZ)
    mau = random.choice(['tam_giac_can', 'hinh_thoi', 'chu_t', 'chu_m', 'chu_e'])

    if mau == 'tam_giac_can':
        da = 'Hình tam giác cân'
        s = ['Hình chữ nhật', 'Hình bình hành có hai cạnh không bằng nhau', 'Hình thang vuông', 'Hình thoi']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0)--(1.6,0)--(1.6,2.8)--(0,2.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.3)--(0,3.1) node[above] {Nếp gấp};\n'
            '\\draw[line width=1.2pt] (0,2.5)--(1.3,0.2)--(0,0.2);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Khi mở tờ giấy ra, phần cắt đối xứng qua đường nếp gấp tạo thành cạnh bên thứ hai có độ dài bằng cạnh bên đã cắt. Vậy hình thu được là một hình tam giác cân.'
        )
    elif mau == 'hinh_thoi':
        da = 'Hình thoi'
        s = ['Hình chữ nhật', 'Hình thang cân', 'Hình tam giác đều', 'Hình bình hành không có cạnh bằng nhau']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0)--(1.6,0)--(1.6,2.8)--(0,2.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.3)--(0,3.1) node[above] {Nếp gấp};\n'
            '\\draw[line width=1.2pt] (0,2.6)--(0.8,1.4)--(0,0.2);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Đoạn nét liền gồm hai cạnh bằng nhau nối từ nếp gấp ra góc nhọn bên phải và quay lại nếp gấp. Khi mở tờ giấy ra, ta thu được bốn cạnh bằng nhau tạo thành một hình thoi.'
        )
    elif mau == 'chu_t':
        da = 'Chữ cái $T$'
        s = ['Chữ cái $L$', 'Chữ cái $F$', 'Chữ cái $N$', 'Chữ cái $V$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0)--(1.6,0)--(1.6,2.8)--(0,2.8);\n'
            '\\draw[line width=1pt, dashed] (0,-0.3)--(0,3.1) node[above] {Nếp gấp};\n'
            '\\draw[line width=1.2pt] (0,2.5)--(1.3,2.5)--(1.3,2.1)--(0.22,2.1)--(0.22,0.2)--(0,0.2);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Khi mở tờ giấy đối xứng qua nếp gấp thẳng đứng, thanh ngang ở trên kéo dài sang hai phía và thân thẳng đứng nằm ở chính giữa, tạo thành chữ cái $T$.'
        )
    elif mau == 'chu_m':
        da = 'Chữ cái $M$'
        s = ['Chữ cái $N$', 'Chữ cái $W$', 'Chữ cái $A$', 'Chữ cái $H$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0)--(1.6,0)--(1.6,2.8)--(0,2.8);\n'
            '\\draw[line width=1pt, dashed] (1.6,-0.3)--(1.6,3.1) node[above] {Nếp gấp};\n'
            '\\draw[line width=1.2pt] (0.2,0.2)--(0.2,2.5)--(0.5,2.5)--(1.6,0.9);\n'
            '\\draw[line width=1.2pt] (0.5,0.2)--(0.5,1.8)--(1.6,0.2);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Mảnh giấy được gấp dọc theo cạnh bên phải. Khi mở đối xứng sang phải qua nếp gấp, hai nét xiên gặp nhau ở chính giữa phía dưới và hai nét đứng ở hai bên tạo thành chữ cái $M$.'
        )
    else:
        da = 'Chữ cái $E$'
        s = ['Chữ cái $C$', 'Chữ cái $L$', 'Chữ cái $F$', 'Chữ cái $T$']
        das1, das2, das3 = random.sample(s, 3)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=0.8pt, black!45] (0,0)--(2.6,0)--(2.6,1.5)--(0,1.5);\n'
            '\\draw[line width=1pt, dashed] (-0.3,0)--(2.9,0) node[right] {Nếp gấp};\n'
            '\\draw[line width=1.2pt] (0.2,0)--(0.2,1.3)--(2.2,1.3)--(2.2,0.95)--(0.6,0.95)--(0.6,0.22)--(1.9,0.22)--(1.9,0);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        loigiai = (
            'Mảnh giấy được gấp theo đường nếp gấp nằm ngang phía dưới. Khi mở xuống dưới qua nếp gấp, ta thu được ba nét ngang hướng sang phải và một nét đứng bên trái, tạo thành chữ cái $E$.'
        )

    noidungcauhoi = (
        'Gấp đôi một tờ giấy hình chữ nhật theo đường nếp gấp rồi cắt theo đường nét liền đậm như hình vẽ dưới đây. Khi mở phần cắt được ra, ta thu được hình gì?\n%s'
        % (tikz)
    )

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
