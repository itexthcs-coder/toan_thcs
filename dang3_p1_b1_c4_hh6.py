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

def bt_dang3_p1_b1_c4_hh6(self):
    # Dạng 3: Nhận biết số đỉnh, cạnh, góc và đường chéo của hình vuông
    ten_hv = random.choice(['ABCD', 'MNPQ', 'EFGH', 'HKLM'])
    d1, d2, d3, d4 = ten_hv[0], ten_hv[1], ten_hv[2], ten_hv[3]
    dang = random.choice(['so_duong_cheo', 'ten_duong_cheo', 'so_canh_dinh'])

    if dang == 'so_duong_cheo':
        da = '$2$ đường chéo'
        s = ['$1$ đường chéo', '$3$ đường chéo', '$4$ đường chéo', '$6$ đường chéo']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình vuông $%s$ có tất cả bao nhiêu đường chéo?' % (ten_hv))
        loigiai = (
            'Hình vuông $%s$ có $2$ đường chéo là $%s%s$ và $%s%s$.\\\\Vậy đáp án đúng là $2$ đường chéo.'
            % (ten_hv, d1, d3, d2, d4)
        )
    elif dang == 'ten_duong_cheo':
        da = '$%s%s$ và $%s%s$' % (d1, d3, d2, d4)
        s = [
            '$%s%s$ và $%s%s$' % (d1, d2, d3, d4),
            '$%s%s$ và $%s%s$' % (d2, d3, d4, d1),
            '$%s%s$ và $%s%s$' % (d1, d3, d1, d2),
            '$%s%s$ và $%s%s$' % (d2, d4, d3, d4)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hai đường chéo của hình vuông $%s$ là:' % (ten_hv))
        loigiai = (
            'Trong hình vuông $%s$, các cạnh là $%s%s, %s%s, %s%s, %s%s$; còn hai đường chéo là $%s%s$ và $%s%s$.'
            % (ten_hv, d1, d2, d2, d3, d3, d4, d4, d1, d1, d3, d2, d4)
        )
    else:
        yeu_to = random.choice(['đỉnh', 'cạnh', 'góc'])
        da = '$4$'
        s = ['$2$', '$3$', '$6$', '$8$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình vuông $%s$ có tất cả bao nhiêu %s?' % (ten_hv, yeu_to))
        loigiai = ('Hình vuông $%s$ có $4$ đỉnh, $4$ cạnh và $4$ góc.\\\\Vậy số %s là $4$.' % (ten_hv, yeu_to))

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
