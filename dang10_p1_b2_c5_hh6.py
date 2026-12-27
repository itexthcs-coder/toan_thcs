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

def bt_dang10_p1_b2_c5_hh6(self):
    # Dạng 10: Phân biệt mối liên hệ giữa tính có trục đối xứng và có tâm đối xứng
    dang = random.choice(['chon_dung', 'chon_sai', 'hinh_chi_tam', 'hinh_chi_truc'])

    if dang == 'chon_dung':
        da = 'Có hình có tâm đối xứng nhưng không có trục đối xứng (như hình bình hành nói chung)'
        s = [
            'Mọi hình có trục đối xứng đều phải có tâm đối xứng',
            'Mọi hình có tâm đối xứng đều phải có ít nhất một trục đối xứng',
            'Hình có càng nhiều trục đối xứng thì có càng nhiều tâm đối xứng',
            'Không có hình nào vừa có trục đối xứng vừa có tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Nhận định nào sau đây là ĐÚNG về mối liên hệ giữa trục đối xứng và tâm đối xứng?'
        loigiai = (
            'Hình bình hành (không vuông, hai cạnh kề khác nhau) hoặc chữ cái $N, S, Z$ là những hình có tâm đối xứng nhưng không có trục đối xứng. Ngược lại, tam giác đều hay hình thang cân có trục đối xứng nhưng không có tâm đối xứng.'
        )
    elif dang == 'chon_sai':
        da = 'Một hình có trục đối xứng thì chắc chắn phải có tâm đối xứng'
        s = [
            'Hình vuông vừa có trục đối xứng vừa có tâm đối xứng',
            'Đoạn thẳng vừa có trục đối xứng vừa có tâm đối xứng',
            'Hình tròn có vô số trục đối xứng và có đúng $1$ tâm đối xứng'
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = 'Phát biểu nào sau đây là SAI?'
        loigiai = (
            'Có nhiều hình có trục đối xứng nhưng không có tâm đối xứng, chẳng hạn tam giác đều, tam giác cân hoặc hình thang cân. Vì vậy phát biểu đầu tiên là sai.'
        )
    elif dang == 'hinh_chi_tam':
        ch = random.choice(['N', 'S', 'Z'])
        h_ca2 = random.choice(['H', 'I', 'X'])
        h_chi_truc = random.choice(['A', 'M', 'T'])
        h_ko = random.choice(['F', 'G', 'P'])
        da = 'Chữ cái $%s$' % (ch)
        das1 = 'Chữ cái $%s$' % (h_ca2)
        das2 = 'Chữ cái $%s$' % (h_chi_truc)
        das3 = 'Chữ cái $%s$' % (h_ko)
        noidungcauhoi = 'Trong các chữ cái in hoa (viết theo nét cân đối) sau đây, chữ cái nào CÓ tâm đối xứng nhưng KHÔNG có trục đối xứng?'
        loigiai = (
            'Chữ cái $%s$ có tâm đối xứng ở chính giữa nhưng không có trục đối xứng nào. Chữ $%s$ có cả trục đối xứng và tâm đối xứng; chữ $%s$ chỉ có trục đối xứng; chữ $%s$ không có cả hai.'
            % (ch, h_ca2, h_chi_truc, h_ko)
        )
    else:
        h = random.choice(['Tam giác đều', 'Hình thang cân (hai đáy không bằng nhau)', 'Tam giác cân (không đều)'])
        da = h
        s = ['Hình bình hành (hai cạnh kề khác nhau, không có góc vuông)', 'Hình chữ nhật', 'Hình thoi', 'Hình lục giác đều']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Hình nào sau đây CÓ trục đối xứng nhưng KHÔNG có tâm đối xứng?'
        loigiai = (
            '%s có trục đối xứng nhưng không có tâm đối xứng. Ba hình còn lại đều có tâm đối xứng.'
            % (h)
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
