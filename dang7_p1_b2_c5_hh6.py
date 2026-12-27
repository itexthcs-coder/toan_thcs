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

def bt_dang7_p1_b2_c5_hh6(self):
    # Dạng 7: Nhận biết điểm O có là tâm đối xứng của hình trên lưới ô vuông hay không (kiểu Bài 5.6, TikZ)
    names = ['Hình $1$', 'Hình $2$', 'Hình $3$', 'Hình $4$']
    # 1 hinh dung tam O va 3 hinh O lech tam (hoac hinh khong co tam doi xung)!
    # Co the random 2 kieu hoi: tim hinh O LA tam doi xung, hoac tim hinh O KHONG la tam doi xung
    kieu = random.choice(['tim_la_tam', 'tim_khong_la_tam'])

    # Cac hinh mau (moi hinh ve trong 2.4 x 2.4):
    # dung_1: Hinh vuong va hinh thoi dong tam O tai (1.2, 1.2)
    h_dung1 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (0.4,0.4) rectangle (2.0,2.0);\n'
        '\\draw[line width=1pt] (1.2,2.2)--(2.2,1.2)--(1.2,0.2)--(0.2,1.2)--cycle;\n'
        '\\fill (1.2,1.2) circle (1.5pt) node[below right] {$O$};',
        'hình gồm hình vuông và hình thoi đồng tâm có $O$ nằm đúng giao điểm các đường chéo'
    )
    # dung_2: Hinh chu thap doi xung co O tai tam (1.2, 1.2)
    h_dung2 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (0.8,0.4)--(1.6,0.4)--(1.6,0.8)--(2.0,0.8)--(2.0,1.6)--(1.6,1.6)--(1.6,2.0)--(0.8,2.0)--(0.8,1.6)--(0.4,1.6)--(0.4,0.8)--(0.8,0.8)--cycle;\n'
        '\\fill (1.2,1.2) circle (1.5pt) node[below right] {$O$};',
        'hình chữ thập đều có $O$ nằm đúng tâm ở chính giữa'
    )
    # dung_3: Hai duong tron dong tam O (1.2, 1.2)
    h_dung3 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (1.2,1.2) circle (0.95);\n'
        '\\draw[line width=1pt] (1.2,1.2) circle (0.5);\n'
        '\\fill (1.2,1.2) circle (1.5pt) node[below right] {$O$};',
        'hai hình tròn đồng tâm $O$'
    )
    # sai_1: Hai duong tron khong dong tam (giong Bai 5.6b)
    h_sai1 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (1.2,1.0) circle (0.9);\n'
        '\\draw[line width=1pt] (1.2,1.5) circle (0.55);\n'
        '\\fill (1.2,1.3) circle (1.5pt) node[below right] {$O$};',
        'hai đường tròn lệch nhau nên $O$ không phải tâm đối xứng'
    )
    # sai_2: Hinh chu nhat voi O lech tam
    h_sai2 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (0.4,0.4) rectangle (2.0,2.0);\n'
        '\\fill (0.8,1.2) circle (1.5pt) node[below right] {$O$};',
        'điểm $O$ nằm lệch sang trái, không phải tâm hình vuông'
    )
    # sai_3: Chong chong 3 canh (giong Bai 5.6d)
    h_sai3 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (1.2,1.2)--(1.2,2.0)--(0.9,2.0);\n'
        '\\draw[line width=1pt] (1.2,1.2)--(0.5,0.8)--(0.65,0.55);\n'
        '\\draw[line width=1pt] (1.2,1.2)--(1.9,0.8)--(1.75,1.05);\n'
        '\\fill (1.2,1.2) circle (1.5pt) node[above right] {$O$};',
        'hình có $3$ nhánh quay đều nên khi quay nửa vòng quanh $O$ không chồng khít lên chính nó'
    )
    # sai_4: Tam giac deu voi O o trong
    h_sai4 = (
        '\\draw[step=0.4cm, black!25, very thin] (0,0) grid (2.4,2.4);\n'
        '\\draw[line width=1pt] (0.4,0.4)--(2.0,0.4)--(1.2,1.9)--cycle;\n'
        '\\fill (1.2,0.9) circle (1.5pt) node[below right] {$O$};',
        'hình tam giác không có tâm đối xứng'
    )

    if kieu == 'tim_la_tam':
        h_target = random.choice([h_dung1, h_dung2, h_dung3])
        h_others = random.sample([h_sai1, h_sai2, h_sai3, h_sai4], 3)
        cau_hoi_text = 'Trong các hình dưới đây, ở hình nào điểm $O$ LÀ tâm đối xứng của hình đó?'
        loigiai_base = 'Ở %s, điểm $O$ là tâm đối xứng (vì %s). Các hình còn lại điểm $O$ nằm lệch hoặc hình không có tâm đối xứng.'
    else:
        h_target = random.choice([h_sai1, h_sai2, h_sai3, h_sai4])
        h_others = [h_dung1, h_dung2, h_dung3]
        cau_hoi_text = 'Trong các hình dưới đây, ở hình nào điểm $O$ KHÔNG phải là tâm đối xứng của hình đó?'
        loigiai_base = 'Ở %s, điểm $O$ không phải là tâm đối xứng (vì %s). Cả ba hình còn lại đều nhận $O$ làm tâm đối xứng.'

    items = [(True, h_target)] + [(False, h) for h in h_others]
    random.shuffle(items)

    true_idx = [i for i, it in enumerate(items) if it[0]][0]
    da = names[true_idx]
    wrongs = [names[i] for i in range(4) if i != true_idx]

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(0,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(2.9,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(5.8,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
        '\\begin{scope}[shift={(8.7,0)}]\n%s\n\\node[below] at (1.2,-0.15) {%s};\n\\end{scope}\n'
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
