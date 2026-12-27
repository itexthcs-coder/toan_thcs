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

def bt_dang12_p1_b2_c5_hh6(self):
    # Dạng 12: Đếm số hình phẳng hoặc chữ cái có tâm đối xứng trong một dãy cho trước
    dang = random.choice(['dem_hinh', 'dem_chu'])

    if dang == 'dem_hinh':
        co_t = ['hình bình hành', 'hình thoi', 'hình chữ nhật', 'hình vuông', 'hình lục giác đều', 'hình tròn']
        ko_t = ['tam giác đều', 'hình thang cân (hai đáy không bằng nhau)', 'hình ngũ giác đều', 'tam giác có $3$ cạnh khác nhau', 'hình thang vuông']
        k = random.choice([2, 3, 4])
        nhom_co = random.sample(co_t, k)
        nhom_ko = random.sample(ko_t, 5 - k)
        tat_ca = nhom_co + nhom_ko
        random.shuffle(tat_ca)
        day_h = ', '.join(tat_ca)
        da = '$%s$' % (k)
        w = random.sample([i for i in [1, 2, 3, 4, 5] if i != k], 3)
        das1, das2, das3 = '$%s$' % (w[0]), '$%s$' % (w[1]), '$%s$' % (w[2])
        noidungcauhoi = ('Cho các hình phẳng sau: %s. Có bao nhiêu hình trong danh sách trên là hình có tâm đối xứng?' % (day_h))
        loigiai = (
            'Các hình có tâm đối xứng là: %s (có $%s$ hình). Các hình không có tâm đối xứng là: %s.\\\\Vậy có $%s$ hình có tâm đối xứng.'
            % (', '.join(nhom_co), k, ', '.join(nhom_ko), k)
        )
    else:
        co_c = ['H', 'I', 'N', 'O', 'S', 'X', 'Z']
        ko_c = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'K', 'L', 'M', 'P', 'T']
        k = random.choice([2, 3, 4])
        nhom_co = random.sample(co_c, k)
        nhom_ko = random.sample(ko_c, 6 - k)
        tat_ca = nhom_co + nhom_ko
        random.shuffle(tat_ca)
        day_c = ', '.join(['$%s$' % c for c in tat_ca])
        da = '$%s$' % (k)
        w = random.sample([i for i in [1, 2, 3, 4, 5] if i != k], 3)
        das1, das2, das3 = '$%s$' % (w[0]), '$%s$' % (w[1]), '$%s$' % (w[2])
        noidungcauhoi = (
            'Cho dãy $6$ chữ cái in hoa (viết theo nét cân đối): %s. Có bao nhiêu chữ cái trong dãy trên CÓ tâm đối xứng?'
            % (day_c)
        )
        loigiai = (
            'Các chữ cái có tâm đối xứng gồm: %s ($%s$ chữ cái). Các chữ cái không có tâm đối xứng gồm: %s.\\\\Vậy có tất cả $%s$ chữ cái có tâm đối xứng.'
            % (', '.join(['$%s$' % c for c in sorted(nhom_co)]), k, ', '.join(['$%s$' % c for c in sorted(nhom_ko)]), k)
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
