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

def bt_dang5_p1_b1_c5_hh6(self):
    # Dạng 5: Trục đối xứng của tam giác đều và tam giác cân
    dang = random.choice(['deu_so', 'deu_mota', 'can_so', 'can_mota', 'thuong_so'])
    ten_tg = random.choice(['ABC', 'MNP', 'DEF', 'HIK'])
    d1, d2, d3 = ten_tg[0], ten_tg[1], ten_tg[2]

    if dang == 'deu_so':
        a = random.choice([4, 5, 6, 7, 8, 9])
        da = '$3$'
        s = ['$1$', '$2$', '$6$', '$0$', 'Vô số']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tam giác đều $%s$ có cạnh bằng $%s$ cm có bao nhiêu trục đối xứng?' % (ten_tg, a))
        loigiai = (
            'Tam giác đều $%s$ có $3$ trục đối xứng, mỗi trục là đường thẳng đi qua một đỉnh và trung điểm của cạnh đối diện.'
            % (ten_tg)
        )
    elif dang == 'deu_mota':
        da = 'Mỗi đường thẳng đi qua một đỉnh và trung điểm của cạnh đối diện'
        s = [
            'Mỗi đường thẳng song song với một cạnh của tam giác',
            'Chỉ có đúng một đường thẳng đi qua đỉnh $%s$ và trung điểm $%s%s$' % (d1, d2, d3),
            'Ba đường thẳng chứa ba cạnh của tam giác đều',
            'Ba đường thẳng nối trung điểm của từng cặp cạnh'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Các trục đối xứng của tam giác đều $%s$ là:' % (ten_tg))
        loigiai = (
            'Khi gấp tam giác đều $%s$ theo đường thẳng đi qua một đỉnh và trung điểm cạnh đối diện, hai nửa tam giác chồng khít lên nhau. Do đó, các trục đối xứng của tam giác đều là $3$ đường thẳng đi qua mỗi đỉnh và trung điểm cạnh đối diện.'
            % (ten_tg)
        )
    elif dang == 'can_so':
        b = random.choice([5, 6, 7, 8])
        c = random.choice([3, 4, 9, 10])
        while c == b or c >= 2 * b:
            c = random.choice([3, 4, 9, 10])
        da = '$1$'
        s = ['$0$', '$2$', '$3$', '$4$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho tam giác $%s$ cân tại $%s$ có $%s%s = %s%s = %s$ cm và $%s%s = %s$ cm. Tam giác $%s$ có bao nhiêu trục đối xứng?'
            % (ten_tg, d1, d1, d2, d1, d3, b, d2, d3, c, ten_tg)
        )
        loigiai = (
            'Vì $%s%s = %s%s \\neq %s%s$ nên tam giác $%s$ cân tại $%s$ nhưng không đều. Nó có đúng $1$ trục đối xứng là đường thẳng đi qua đỉnh $%s$ và trung điểm của cạnh đáy $%s%s$.'
            % (d1, d2, d1, d3, d2, d3, ten_tg, d1, d1, d2, d3)
        )
    elif dang == 'can_mota':
        m = random.choice([ch for ch in ['M', 'H', 'I', 'K', 'E', 'N'] if ch not in ten_tg])
        da = 'Đường thẳng $%s%s$' % (d1, m)
        s = [
            'Đường thẳng $%s%s$' % (d2, d3),
            'Đường thẳng $%s%s$' % (d1, d2),
            'Đường thẳng $%s%s$' % (d1, d3),
            'Đường thẳng qua $%s$ và trung điểm của $%s%s$' % (d2, d1, d3)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho tam giác $%s$ cân tại $%s$ ($%s%s \\neq %s%s$). Gọi $%s$ là trung điểm của cạnh $%s%s$. Đường thẳng nào sau đây là trục đối xứng của tam giác $%s$?'
            % (ten_tg, d1, d1, d2, d2, d3, m, d2, d3, ten_tg)
        )
        loigiai = (
            'Tam giác $%s$ cân tại $%s$ có cạnh đáy là $%s%s$. Trục đối xứng duy nhất của nó đi qua đỉnh $%s$ và trung điểm $%s$ của cạnh đáy $%s%s$, tức là đường thẳng $%s%s$.'
            % (ten_tg, d1, d2, d3, d1, m, d2, d3, d1, m)
        )
    else:
        bo_canh = random.choice([(3, 4, 5), (4, 5, 6), (5, 7, 9), (6, 8, 10)])
        da = '$0$'
        s = ['$1$', '$2$', '$3$', '$4$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho tam giác $%s$ có độ dài ba cạnh lần lượt là $%s$ cm, $%s$ cm, $%s$ cm. Tam giác $%s$ có bao nhiêu trục đối xứng?'
            % (ten_tg, bo_canh[0], bo_canh[1], bo_canh[2], ten_tg)
        )
        loigiai = (
            'Tam giác $%s$ có ba cạnh $%s$ cm, $%s$ cm, $%s$ cm đôi một khác nhau nên là tam giác thường (không cân, không đều). Do đó tam giác $%s$ không có trục đối xứng (số trục đối xứng bằng $0$).'
            % (ten_tg, bo_canh[0], bo_canh[1], bo_canh[2], ten_tg)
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
