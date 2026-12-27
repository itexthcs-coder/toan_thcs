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

def bt_dang12_p1_b1_c5_hh6(self):
    # Dạng 12: Xác định số trục đối xứng và vị trí trục của các chữ cái in hoa đặc biệt
    mot_doc = ['A', 'M', 'T', 'U', 'V', 'W', 'Y']
    mot_ngang = ['B', 'C', 'D', 'E']
    hai_truc = ['H', 'I', 'X']
    khong_truc = ['F', 'G', 'N', 'P', 'R', 'S', 'Z']

    dang = random.choice(['hai_truc', 'truc_ngang', 'truc_doc', 'dem_truc_chu'])

    if dang == 'hai_truc':
        c_true = random.choice(hai_truc)
        c1 = random.choice(mot_doc)
        c2 = random.choice(mot_ngang)
        c3 = random.choice(khong_truc)
        da = 'Chữ cái $%s$' % (c_true)
        das1, das2, das3 = 'Chữ cái $%s$' % (c1), 'Chữ cái $%s$' % (c2), 'Chữ cái $%s$' % (c3)
        noidungcauhoi = 'Xét các chữ cái in hoa viết theo nét cân đối đều nhau, chữ cái nào sau đây có đúng $2$ trục đối xứng?'
        loigiai = (
            'Chữ cái $%s$ có đúng $2$ trục đối xứng (một trục nằm ngang và một trục thẳng đứng). Chữ cái $%s$ chỉ có $1$ trục đối xứng thẳng đứng, $%s$ chỉ có $1$ trục đối xứng nằm ngang, còn $%s$ không có trục đối xứng.'
            % (c_true, c1, c2, c3)
        )
    elif dang == 'truc_ngang':
        c_true = random.choice(mot_ngang)
        c1, c2 = random.sample(mot_doc, 2)
        c3 = random.choice(khong_truc)
        da = 'Chữ cái $%s$' % (c_true)
        das1, das2, das3 = 'Chữ cái $%s$' % (c1), 'Chữ cái $%s$' % (c2), 'Chữ cái $%s$' % (c3)
        noidungcauhoi = 'Chữ cái in hoa cân đối nào sau đây có trục đối xứng là đường thẳng nằm ngang?'
        loigiai = (
            'Chữ cái $%s$ có đúng $1$ trục đối xứng là đường thẳng nằm ngang đi qua giữa chữ. Các chữ cái $%s, %s$ có trục đối xứng thẳng đứng, còn $%s$ không có trục đối xứng.'
            % (c_true, c1, c2, c3)
        )
    elif dang == 'truc_doc':
        c_true = random.choice(mot_doc)
        c1, c2 = random.sample(mot_ngang, 2)
        c3 = random.choice(khong_truc)
        da = 'Chữ cái $%s$' % (c_true)
        das1, das2, das3 = 'Chữ cái $%s$' % (c1), 'Chữ cái $%s$' % (c2), 'Chữ cái $%s$' % (c3)
        noidungcauhoi = 'Chữ cái in hoa cân đối nào sau đây có trục đối xứng là đường thẳng thẳng đứng?'
        loigiai = (
            'Chữ cái $%s$ có trục đối xứng là đường thẳng thẳng đứng đi qua chính giữa chữ. Các chữ cái $%s, %s$ có trục đối xứng nằm ngang, còn $%s$ không có trục đối xứng.'
            % (c_true, c1, c2, c3)
        )
    else:
        nhom = random.choice(['hai', 'doc', 'ngang', 'khong'])
        if nhom == 'hai':
            ch = random.choice(hai_truc)
            k = 2
            mota = 'một trục thẳng đứng và một trục nằm ngang'
        elif nhom == 'doc':
            ch = random.choice(mot_doc)
            k = 1
            mota = 'một trục đối xứng thẳng đứng'
        elif nhom == 'ngang':
            ch = random.choice(mot_ngang)
            k = 1
            mota = 'một trục đối xứng nằm ngang'
        else:
            ch = random.choice(khong_truc)
            k = 0
            mota = 'không có đường thẳng nào chia chữ thành hai phần chồng khít khi gấp'
        da = '$%s$' % (k)
        pool = [i for i in [0, 1, 2, 3, 4] if i != k]
        w = random.sample(pool, 3)
        das1, das2, das3 = '$%s$' % (w[0]), '$%s$' % (w[1]), '$%s$' % (w[2])
        noidungcauhoi = ('Chữ cái in hoa $%s$ (viết theo nét cân đối) có bao nhiêu trục đối xứng?' % (ch))
        loigiai = ('Chữ cái $%s$ viết theo nét cân đối có %s. Vậy số trục đối xứng của chữ $%s$ là $%s$.' % (ch, mota, ch, k))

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
