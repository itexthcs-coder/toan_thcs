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

def bt_dang8_p1_b2_c5_hh6(self):
    # Dạng 8: Nhận biết hình có tâm đối xứng trong nhóm hình đa giác cánh quay/ngôi sao (kiểu H5.7 & 5.18, TikZ)
    names = ['Hình $1$', 'Hình $2$', 'Hình $3$', 'Hình $4$']
    kieu = random.choice(['tim_co', 'tim_khong'])

    # Hinh co tam doi xung (canh chan):
    co_2 = (
        '\\draw[line width=1pt, fill=black!15] (0,0)--(0.35,1.05)--(-0.35,1.05)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(-0.35,-1.05)--(0.35,-1.05)--cycle;\n'
        '\\fill (0,0) circle (1.5pt);',
        'chong chóng $2$ cánh đối xứng nhau qua tâm quay ở giữa'
    )
    co_4 = (
        '\\draw[line width=1pt, fill=black!15] (0,0)--(0.28,1.0)--(-0.28,1.0)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(1.0,-0.28)--(1.0,0.28)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(-0.28,-1.0)--(0.28,-1.0)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(-1.0,0.28)--(-1.0,-0.28)--cycle;\n'
        '\\fill (0,0) circle (1.5pt);',
        'chong chóng $4$ cánh đều nhau (số cánh chẵn)'
    )
    co_sao6 = (
        '\\draw[line width=1pt] (90:1.05)--(210:1.05)--(330:1.05)--cycle;\n'
        '\\draw[line width=1pt] (270:1.05)--(30:1.05)--(150:1.05)--cycle;',
        'hình ngôi sao $6$ cánh đều'
    )
    co_sao4 = (
        '\\draw[line width=1pt, fill=black!15] (0,1.05)--(0.28,0.28)--(1.05,0)--(0.28,-0.28)--(0,-1.05)--(-0.28,-0.28)--(-1.05,0)--(-0.28,0.28)--cycle;',
        'hình ngôi sao $4$ cánh đều'
    )

    # Hinh khong co tam doi xung (canh le / ngu giac):
    khong_3 = (
        '\\draw[line width=1pt, fill=black!15] (0,0)--(75:1.05)--(105:1.05)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(195:1.05)--(225:1.05)--cycle;\n'
        '\\draw[line width=1pt, fill=black!15] (0,0)--(315:1.05)--(345:1.05)--cycle;\n'
        '\\fill (0,0) circle (1.5pt);',
        'chong chóng $3$ cánh đều (số cánh lẻ)'
    )
    khong_sao5 = (
        '\\draw[line width=1pt] (90:1.05)--(126:0.42)--(162:1.05)--(198:0.42)--(234:1.05)--(270:0.42)--(306:1.05)--(342:0.42)--(18:1.05)--(54:0.42)--cycle;',
        'hình ngôi sao $5$ cánh đều'
    )
    khong_ngugiac = (
        '\\draw[line width=1pt] (90:1.0)--(162:1.0)--(234:1.0)--(306:1.0)--(18:1.0)--cycle;',
        'hình ngũ giác đều ($5$ đỉnh)'
    )
    khong_tgdeu = (
        '\\draw[line width=1pt] (90:1.0)--(210:1.0)--(330:1.0)--cycle;',
        'hình tam giác đều ($3$ đỉnh)'
    )

    if kieu == 'tim_co':
        h_target = random.choice([co_2, co_4, co_sao6, co_sao4])
        h_others = random.sample([khong_3, khong_sao5, khong_ngugiac, khong_tgdeu], 3)
        cau_hoi_text = 'Trong các hình dưới đây, hình nào LÀ hình có tâm đối xứng?'
        loigiai_base = '%s là hình có tâm đối xứng (vì đó là %s, khi quay nửa vòng quanh tâm thu được hình chồng khít với chính nó). Ba hình còn lại đều có số cánh hoặc số đỉnh lẻ nên không có tâm đối xứng.'
    else:
        h_target = random.choice([khong_3, khong_sao5, khong_ngugiac, khong_tgdeu])
        h_others = random.sample([co_2, co_4, co_sao6, co_sao4], 3)
        cau_hoi_text = 'Trong các hình dưới đây, hình nào KHÔNG có tâm đối xứng?'
        loigiai_base = '%s không có tâm đối xứng (vì đó là %s, khi quay nửa vòng quanh tâm không chồng khít lên vị trí ban đầu). Ba hình còn lại đều có tâm đối xứng.'

    items = [(True, h_target)] + [(False, h) for h in h_others]
    random.shuffle(items)

    true_idx = [i for i, it in enumerate(items) if it[0]][0]
    da = names[true_idx]
    wrongs = [names[i] for i in range(4) if i != true_idx]

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n%s\n\\node[below] at (0,-1.25) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(2.9,0)}]\n%s\n\\node[below] at (0,-1.25) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(5.8,0)}]\n%s\n\\node[below] at (0,-1.25) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(8.7,0)}]\n%s\n\\node[below] at (0,-1.25) {%s};\n\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (items[0][1][0], names[0], items[1][1][0], names[1], items[2][1][0], names[2], items[3][1][0], names[3])
    )

    noidungcauhoi = ('%s\n%s' % (cau_hoi_text, tikz))
    loigiai = loigiai_base % (da, h_target[1])

    list_1 = ['\\True ' + str(da), wrongs[0], wrongs[1], wrongs[2]]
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
