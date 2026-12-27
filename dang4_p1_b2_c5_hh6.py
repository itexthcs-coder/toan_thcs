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

def bt_dang4_p1_b2_c5_hh6(self):
    # Dạng 4: Tâm đối xứng của hình chữ nhật và hình vuông
    dang = random.choice(['hcn_tam', 'hv_tam', 'so_truc_tam', 'chon_sai'])
    ten = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    tam = random.choice(['O', 'I', 'K'])

    if dang == 'hcn_tam':
        da = 'Giao điểm $%s$ của hai đường chéo $%s%s$ và $%s%s$' % (tam, d0, d2, d1, d3)
        s = [
            'Trung điểm của cạnh $%s%s$' % (d0, d1),
            'Trung điểm của cạnh $%s%s$' % (d1, d2),
            'Hình chữ nhật không có tâm đối xứng',
            'Đỉnh $%s$ của hình chữ nhật' % (d0)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình chữ nhật $%s$ có hai đường chéo $%s%s$ và $%s%s$ cắt nhau tại $%s$. Tâm đối xứng của hình chữ nhật $%s$ là:'
            % (ten, d0, d2, d1, d3, tam, ten)
        )
        loigiai = (
            'Theo nhận xét trong bài học, tâm đối xứng của hình chữ nhật $%s$ là giao điểm $%s$ của hai đường chéo $%s%s$ và $%s%s$.'
            % (ten, tam, d0, d2, d1, d3)
        )
    elif dang == 'hv_tam':
        a = random.choice([4, 5, 6, 8])
        da = 'Giao điểm của hai đường chéo của hình vuông $%s$' % (ten)
        s = [
            'Trung điểm của một cạnh bất kì của hình vuông $%s$' % (ten),
            'Hình vuông $%s$ có $4$ tâm đối xứng' % (ten),
            'Một đỉnh bất kì của hình vuông $%s$' % (ten),
            'Hình vuông không có tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tâm đối xứng của hình vuông $%s$ cạnh $%s\\text{ cm}$ là điểm nào sau đây?' % (ten, a))
        loigiai = (
            'Hình vuông $%s$ có tâm đối xứng là giao điểm của hai đường chéo $%s%s$ và $%s%s$ (đồng thời là giao điểm của hai đường nối trung điểm các cặp cạnh đối diện).'
            % (ten, d0, d2, d1, d3)
        )
    elif dang == 'so_truc_tam':
        da = 'Hình vuông $%s$ có $4$ trục đối xứng và $1$ tâm đối xứng' % (ten)
        s = [
            'Hình vuông $%s$ có $4$ trục đối xứng và $4$ tâm đối xứng' % (ten),
            'Hình vuông $%s$ có $2$ trục đối xứng và $1$ tâm đối xứng' % (ten),
            'Hình chữ nhật không vuông có $4$ trục đối xứng và $1$ tâm đối xứng',
            'Hình chữ nhật không vuông có $2$ trục đối xứng và $2$ tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Phát biểu nào sau đây đúng về số trục đối xứng và số tâm đối xứng?'
        loigiai = (
            'Hình vuông $%s$ có $4$ trục đối xứng (hai đường chéo và hai đường thẳng đi qua trung điểm cặp cạnh đối diện) và có đúng $1$ tâm đối xứng là giao điểm hai đường chéo.'
            % (ten)
        )
    else:
        da = 'Hình chữ nhật có hai kích thước khác nhau không có tâm đối xứng'
        s = [
            'Hình vuông có tâm đối xứng là giao điểm của hai đường chéo',
            'Hình chữ nhật có tâm đối xứng là giao điểm của hai đường chéo',
            'Giao điểm hai trục đối xứng của hình chữ nhật trùng với tâm đối xứng của nó'
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = 'Khẳng định nào sau đây là SAI về hình chữ nhật và hình vuông?'
        loigiai = (
            'Mọi hình chữ nhật (kể cả khi chiều dài khác chiều rộng) đều có tâm đối xứng là giao điểm của hai đường chéo.'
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
