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

def bt_dang7_p1_b1_c5_hh6(self):
    # Dạng 7: Trục đối xứng của hình thoi
    dang = random.choice(['so_truc', 'mota', 'ten_duong_cheo', 'chon_sai'])
    ten_h = random.choice(['ABCD', 'MNPQ', 'EFGH', 'IJKL'])
    a, b, c, d = ten_h[0], ten_h[1], ten_h[2], ten_h[3]
    canh = random.choice([4, 5, 6, 7, 8])

    if dang == 'so_truc':
        da = '$2$'
        s = ['$1$', '$4$', '$0$', '$3$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Hình thoi $%s$ (không phải hình vuông) có độ dài cạnh bằng $%s$ cm có bao nhiêu trục đối xứng?'
            % (ten_h, canh)
        )
        loigiai = (
            'Hình thoi không phải hình vuông có đúng $2$ trục đối xứng là hai đường thẳng chứa hai đường chéo $%s%s$ và $%s%s$.'
            % (a, c, b, d)
        )
    elif dang == 'mota':
        da = 'Mỗi đường thẳng chứa một đường chéo của hình thoi'
        s = [
            'Mỗi đường thẳng đi qua trung điểm hai cạnh đối diện',
            'Mỗi đường thẳng chứa một cạnh của hình thoi',
            'Mỗi đường thẳng bất kì đi qua giao điểm hai đường chéo',
            'Chỉ có đường chéo lớn mới là trục đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Trục đối xứng của hình thoi $%s$ (không là hình vuông) là:' % (ten_h))
        loigiai = (
            'Theo nhận xét trong bài học, mỗi đường chéo là một trục đối xứng của hình thoi. Các đường thẳng đi qua trung điểm hai cạnh đối diện của hình thoi không vuông không phải là trục đối xứng.'
        )
    elif dang == 'ten_duong_cheo':
        da = 'Đường thẳng $%s%s$ và đường thẳng $%s%s$' % (a, c, b, d)
        s = [
            'Đường thẳng $%s%s$ và đường thẳng $%s%s$' % (a, b, c, d),
            'Đường thẳng $%s%s$ và đường thẳng $%s%s$' % (b, c, d, a),
            'Chỉ có duy nhất đường thẳng $%s%s$' % (a, c),
            'Đường thẳng đi qua trung điểm hai cặp cạnh đối diện'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hai trục đối xứng của hình thoi $%s$ (với $\\widehat{%s} \\neq 90^\\circ$) là:' % (ten_h, a))
        loigiai = (
            'Hai đường chéo của hình thoi $%s$ là $%s%s$ và $%s%s$. Do đó hai trục đối xứng của hình thoi $%s$ là đường thẳng $%s%s$ và đường thẳng $%s%s$.'
            % (ten_h, a, c, b, d, ten_h, a, c, b, d)
        )
    else:
        da = 'Đường thẳng đi qua trung điểm của $%s%s$ và $%s%s$ là trục đối xứng của hình thoi $%s$' % (a, b, c, d, ten_h)
        s = [
            'Đường thẳng $%s%s$ là một trục đối xứng của hình thoi $%s$' % (a, c, ten_h),
            'Đường thẳng $%s%s$ là một trục đối xứng của hình thoi $%s$' % (b, d, ten_h),
            'Hình thoi $%s$ có đúng $2$ trục đối xứng' % (ten_h)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = (
            'Cho hình thoi $%s$ có $\\widehat{%s} = 60^\\circ$ và cạnh bằng $%s$ cm. Khẳng định nào sau đây là SAI?'
            % (ten_h, a, canh)
        )
        loigiai = (
            'Hình thoi $%s$ có $\\widehat{%s} = 60^\\circ$ nên không phải là hình vuông. Nó chỉ có $2$ trục đối xứng là hai đường chéo $%s%s$ và $%s%s$; đường thẳng nối trung điểm hai cạnh đối diện không phải là trục đối xứng.'
            % (ten_h, a, a, c, b, d)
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
