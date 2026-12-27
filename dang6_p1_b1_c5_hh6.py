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

def bt_dang6_p1_b1_c5_hh6(self):
    # Dạng 6: Trục đối xứng của hình chữ nhật
    dang = random.choice(['so_truc', 'mota', 'trung_diem', 'duong_cheo_sai'])
    ten_h = random.choice(['ABCD', 'MNPQ', 'EFGH', 'HKLM'])
    a, b = ten_h[0], ten_h[1]
    c, d = ten_h[2], ten_h[3]
    cd, cr = random.choice([(6, 4), (7, 3), (8, 5), (9, 4)])

    if dang == 'so_truc':
        da = '$2$'
        s = ['$1$', '$4$', '$0$', '$3$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Hình chữ nhật $%s$ có kích thước $%s$ cm và $%s$ cm có bao nhiêu trục đối xứng?'
            % (ten_h, cd, cr)
        )
        loigiai = (
            'Hình chữ nhật có hai kích thước khác nhau ($%s$ cm $\\neq %s$ cm) có đúng $2$ trục đối xứng là hai đường thẳng đi qua trung điểm hai cặp cạnh đối diện.'
            % (cd, cr)
        )
    elif dang == 'mota':
        da = 'Mỗi đường thẳng đi qua trung điểm hai cạnh đối diện của hình chữ nhật'
        s = [
            'Mỗi đường chéo của hình chữ nhật',
            'Mỗi đường thẳng chứa một cạnh của hình chữ nhật',
            'Mỗi đường thẳng bất kì đi qua giao điểm hai đường chéo',
            'Chỉ có một đường thẳng đi qua trung điểm hai cạnh dài'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Trục đối xứng của hình chữ nhật $%s$ ($%s%s \\neq %s%s$) là:' % (ten_h, a, b, b, c))
        loigiai = (
            'Theo nhận xét trong bài học, mỗi đường thẳng đi qua trung điểm hai cạnh đối diện là một trục đối xứng của hình chữ nhật. Hai đường chéo của hình chữ nhật không vuông không phải là trục đối xứng.'
        )
    elif dang == 'trung_diem':
        ten_h_td = random.choice(['ABCD', 'MNPQ', 'HKLM'])
        ta, tb, tc, td = ten_h_td[0], ten_h_td[1], ten_h_td[2], ten_h_td[3]
        da = 'Đường thẳng $IJ$ và đường thẳng $EF$'
        s = [
            'Đường thẳng $%s%s$ và đường thẳng $%s%s$' % (ta, tc, tb, td),
            'Đường thẳng $IE$ và đường thẳng $JF$',
            'Đường thẳng $%s%s$ và đường thẳng $IJ$' % (ta, tc),
            'Đường thẳng $IF$ và đường thẳng $JE$'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình chữ nhật $%s$ ($%s%s > %s%s$). Gọi $E, I, F, J$ lần lượt là trung điểm của các cạnh $%s%s, %s%s, %s%s, %s%s$. Hai trục đối xứng của hình chữ nhật $%s$ là:'
            % (ten_h_td, ta, tb, tb, tc, ta, tb, tb, tc, tc, td, td, ta, ten_h_td)
        )
        loigiai = (
            'Các cặp cạnh đối diện của hình chữ nhật $%s$ là ($%s%s, %s%s$) và ($%s%s, %s%s$). Hai đường thẳng đi qua trung điểm các cặp cạnh đối diện là $EF$ và $IJ$. Vậy hai trục đối xứng là đường thẳng $IJ$ và đường thẳng $EF$.'
            % (ten_h_td, ta, tb, tc, td, tb, tc, td, ta)
        )
    else:
        da = 'Đường thẳng chứa đường chéo $%s%s$ là một trục đối xứng của hình chữ nhật $%s$' % (a, c, ten_h)
        s = [
            'Hình chữ nhật $%s$ có đúng $2$ trục đối xứng' % (ten_h),
            'Đường thẳng đi qua trung điểm của $%s%s$ và $%s%s$ là một trục đối xứng' % (a, b, c, d),
            'Đường thẳng đi qua trung điểm của $%s%s$ và $%s%s$ là một trục đối xứng' % (b, c, d, a)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = (
            'Cho hình chữ nhật $%s$ có $%s%s = %s$ cm và $%s%s = %s$ cm. Khẳng định nào sau đây là SAI?'
            % (ten_h, a, b, cd, b, c, cr)
        )
        loigiai = (
            'Vì $%s%s \\neq %s%s$, hình chữ nhật $%s$ không phải là hình vuông nên đường chéo $%s%s$ không phải là trục đối xứng (khi gấp theo $%s%s$, hai đỉnh $%s$ và $%s$ không trùng nhau).'
            % (a, b, b, c, ten_h, a, c, a, c, b, d)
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
