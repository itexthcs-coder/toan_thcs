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

def bt_dang10_p1_b1_c5_hh6(self):
    # Dạng 10: Trục đối xứng của hình lục giác đều
    dang = random.choice(['so_truc', 'mota', 'duong_cheo_phu', 'truc_doi_xung_cu_the'])
    ten_h = random.choice(['ABCDEF', 'MNPQRS', 'GHIKLM'])
    p0, p1, p2, p3, p4, p5 = ten_h[0], ten_h[1], ten_h[2], ten_h[3], ten_h[4], ten_h[5]
    canh = random.choice([3, 4, 5, 6, 7])

    if dang == 'so_truc':
        da = '$6$'
        s = ['$3$', '$4$', '$12$', '$2$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình lục giác đều $%s$ có cạnh bằng $%s$ cm có bao nhiêu trục đối xứng?' % (ten_h, canh))
        loigiai = (
            'Hình lục giác đều $%s$ có $6$ trục đối xứng, bao gồm $3$ đường chéo chính và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện.'
            % (ten_h)
        )
    elif dang == 'mota':
        da = '$3$ đường thẳng chứa ba đường chéo chính và $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện'
        s = [
            'Chỉ gồm $3$ đường thẳng chứa ba đường chéo chính',
            'Chỉ gồm $3$ đường thẳng đi qua trung điểm các cặp cạnh đối diện',
            '$6$ đường thẳng chứa $6$ đường chéo phụ của hình lục giác đều',
            '$6$ đường thẳng chứa $6$ cạnh của hình lục giác đều'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tất cả $6$ trục đối xứng của hình lục giác đều $%s$ gồm:' % (ten_h))
        loigiai = (
            'Các trục đối xứng của hình lục giác đều $%s$ gồm $3$ đường chéo chính ($%s%s, %s%s, %s%s$) và $3$ đường thẳng đi qua trung điểm ba cặp cạnh đối diện.'
            % (ten_h, p0, p3, p1, p4, p2, p5)
        )
    elif dang == 'duong_cheo_phu':
        cheo_phu = random.choice([p0 + p2, p1 + p3, p2 + p4, p3 + p5])
        da = 'Đường thẳng $%s$' % (cheo_phu)
        s = [
            'Đường thẳng $%s%s$' % (p0, p3),
            'Đường thẳng $%s%s$' % (p1, p4),
            'Đường thẳng $%s%s$' % (p2, p5),
            'Đường thẳng đi qua trung điểm hai cạnh $%s%s$ và $%s%s$' % (p0, p1, p3, p4)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Trong hình lục giác đều $%s$, đường thẳng nào sau đây KHÔNG phải là trục đối xứng của hình lục giác đều?'
            % (ten_h)
        )
        loigiai = (
            'Ba đường chéo chính $%s%s, %s%s, %s%s$ và các đường thẳng nối trung điểm các cặp cạnh đối diện đều là trục đối xứng của hình lục giác đều $%s$. Còn $%s$ là đường chéo phụ, chia hình thành hai phần không bằng nhau nên không phải trục đối xứng.'
            % (p0, p3, p1, p4, p2, p5, ten_h, cheo_phu)
        )
    else:
        cheo_chinh = random.choice([p0 + p3, p1 + p4, p2 + p5])
        da = 'Đường thẳng $%s$' % (cheo_chinh)
        s = [
            'Đường thẳng $%s%s$' % (p0, p2),
            'Đường thẳng $%s%s$' % (p1, p3),
            'Đường thẳng $%s%s$' % (p0, p1),
            'Đường thẳng $%s%s$' % (p2, p4)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình lục giác đều $%s$. Đường thẳng nào sau đây là một trục đối xứng của hình lục giác đều đó?'
            % (ten_h)
        )
        loigiai = (
            'Trong hình lục giác đều $%s$, đường thẳng $%s$ là một đường chéo chính nên nó là một trục đối xứng của hình lục giác đều (các đường $%s%s, %s%s, %s%s$ là đường chéo phụ hoặc cạnh nên không phải trục đối xứng).'
            % (ten_h, cheo_chinh, p0, p2, p1, p3, p2, p4)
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
