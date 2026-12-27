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

def bt_dang16_p2_b1_c5_hh6(self):
    # Dạng 16: Bài toán thực tế nhận biết và phân loại trục đối xứng của các biển báo giao thông (TikZ)
    names = ['Biển $1$', 'Biển $2$', 'Biển $3$', 'Biển $4$']
    # 4 bien bao chuan trong B21.pdf:
    # b_cam_nguoc: hinh tron + thanh ngang -> 2 truc
    # b_mui_ten: hinh tron + mui ten ngang -> 1 truc
    # b_hai_chieu: tam giac deu + 2 mui ten nguoc chieu len xuong -> 0 truc
    # b_cam_chung: duong tron + vach cheo 45 do -> 2 truc
    specs = [
        ('b_cam_nguoc', 2,
         '\\draw[line width=1.2pt, fill=black!20] (0,0) circle (1.0);\n\\fill[white] (-0.65,-0.16) rectangle (0.65,0.16);\n\\draw[line width=0.8pt] (-0.65,-0.16) rectangle (0.65,0.16);'),
        ('b_mui_ten', 1,
         '\\draw[line width=1.2pt, fill=black!12] (0,0) circle (1.0);\n\\fill[white] (-0.65,-0.16)--(0.15,-0.16)--(0.15,-0.38)--(0.7,0)--(0.15,0.38)--(0.15,0.16)--(-0.65,0.16)--cycle;\n\\draw[line width=0.8pt] (-0.65,-0.16)--(0.15,-0.16)--(0.15,-0.38)--(0.7,0)--(0.15,0.38)--(0.15,0.16)--(-0.65,0.16)--cycle;'),
        ('b_hai_chieu', 0,
         '\\draw[line width=1.4pt, fill=black!10] (-1.05,-0.85)--(1.05,-0.85)--(0,0.95)--cycle;\n\\draw[line width=1pt, ->] (-0.18,-0.55)--(-0.18,0.22);\n\\draw[line width=1pt, ->] (0.18,0.22)--(0.18,-0.55);'),
        ('b_cam_chung', 2,
         '\\draw[line width=1.2pt] (0,0) circle (1.0);\n\\draw[line width=1.2pt] (0,0) circle (0.78);\n\\draw[line width=2.2pt] (135:0.78)--(315:0.78);')
    ]
    random.shuffle(specs)
    mp = {}
    for i, sp in enumerate(specs):
        mp[sp[0]] = names[i]

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n%s\n\\node[below] at (0,-1.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(2.8,0)}]\n%s\n\\node[below] at (0,-1.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(5.6,0)}]\n%s\n\\node[below] at (0,-1.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(8.4,0)}]\n%s\n\\node[below] at (0,-1.15) {%s};\n\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (specs[0][2], names[0], specs[1][2], names[1], specs[2][2], names[2], specs[3][2], names[3])
    )

    b_cn, b_mt, b_hc, b_cc = mp['b_cam_nguoc'], mp['b_mui_ten'], mp['b_hai_chieu'], mp['b_cam_chung']

    noidungcauhoi = (
        'Quan sát mô hình $4$ biển báo giao thông dưới đây (xét cả hình dạng viền ngoài và họa tiết bên trong). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (tikz)
    )

    l1 = [
        ('\\True Trong $4$ biển báo trên, có đúng $3$ biển báo là hình có trục đối xứng',
         'Đúng. %s có $2$ trục đối xứng, %s có $1$ trục đối xứng, %s có $2$ trục đối xứng, riêng %s không có trục đối xứng. Vậy có $3$ biển có trục đối xứng.' % (b_cn, b_mt, b_cc, b_hc)),
        ('Cả $4$ biển báo trên đều là hình có trục đối xứng',
         'Sai. %s có hai mũi tên bên trong ngược chiều nhau (một mũi tên hướng lên bên trái, một mũi tên hướng xuống bên phải) nên không đối xứng.' % (b_hc))
    ]
    l2 = [
        ('\\True %s (biển đường có mũi tên sang phải) chỉ có đúng $1$ trục đối xứng nằm ngang' % (b_mt),
         'Đúng. Đường thẳng nằm ngang đi qua tâm hình tròn và chia đôi dọc theo thân mũi tên là trục đối xứng duy nhất của %s.' % (b_mt)),
        ('%s (biển đường có mũi tên sang phải) có vô số trục đối xứng vì viền ngoài là hình tròn' % (b_mt),
         'Sai. Do bên trong có mũi tên hướng sang phải nên %s chỉ có duy nhất $1$ trục đối xứng nằm ngang.' % (b_mt))
    ]
    l3 = [
        ('\\True %s (biển giao thông hai chiều) không có trục đối xứng nào' % (b_hc),
         'Đúng. Nếu gấp %s theo trục thẳng đứng ở giữa, mũi tên hướng lên ở bên trái sẽ chồng sang vị trí mũi tên hướng xuống ở bên phải nên không chồng khít.' % (b_hc)),
        ('%s (biển giao thông hai chiều) có $3$ trục đối xứng vì có viền là tam giác đều' % (b_hc),
         'Sai. Họa tiết hai mũi tên ngược chiều bên trong làm mất tính đối xứng của tam giác đều nên %s không có trục đối xứng.' % (b_hc))
    ]
    l4 = [
        ('\\True Cả %s và %s đều có đúng $2$ trục đối xứng' % (b_cn, b_cc),
         'Đúng. %s có $1$ trục ngang dọc thanh chữ nhật và $1$ trục đứng vuông góc; %s có $1$ trục dọc theo gạch chéo và $1$ trục đi qua tâm vuông góc với gạch chéo.' % (b_cn, b_cc)),
        ('%s chỉ có đúng $1$ trục đối xứng đi qua vạch gạch chéo' % (b_cc),
         'Sai. Ngoài đường thẳng chứa vạch gạch chéo, đường thẳng đi qua tâm và vuông góc với vạch gạch chéo cũng chia %s thành hai phần chồng khít nên %s có $2$ trục đối xứng.' % (b_cc, b_cc))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
