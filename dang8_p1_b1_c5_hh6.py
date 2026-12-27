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

def bt_dang8_p1_b1_c5_hh6(self):
    # Dạng 8: Trục đối xứng của hình vuông
    dang = random.choice(['so_truc', 'liet_ke', 'trung_diem_cheo', 'chon_sai'])
    ten_h = random.choice(['ABCD', 'MNPQ', 'EFGH', 'PQRS'])
    a, b, c, d = ten_h[0], ten_h[1], ten_h[2], ten_h[3]
    canh = random.choice([3, 4, 5, 6, 8, 10])

    if dang == 'so_truc':
        da = '$4$'
        s = ['$2$', '$1$', '$8$', '$6$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình vuông $%s$ có cạnh bằng $%s$ cm có bao nhiêu trục đối xứng?' % (ten_h, canh))
        loigiai = (
            'Hình vuông $%s$ vừa có tính chất của hình chữ nhật vừa có tính chất của hình thoi nên có tất cả $4$ trục đối xứng: $2$ đường thẳng đi qua trung điểm các cặp cạnh đối diện và $2$ đường thẳng chứa hai đường chéo.'
            % (ten_h)
        )
    elif dang == 'liet_ke':
        da = 'Hai đường thẳng chứa hai đường chéo và hai đường thẳng đi qua trung điểm các cặp cạnh đối diện'
        s = [
            'Chỉ có hai đường thẳng đi qua trung điểm hai cặp cạnh đối diện',
            'Chỉ có hai đường thẳng chứa hai đường chéo của hình vuông',
            'Bốn đường thẳng chứa bốn cạnh của hình vuông',
            'Hai đường thẳng chứa hai đường chéo và bốn đường thẳng chứa bốn cạnh'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Bốn trục đối xứng của hình vuông $%s$ bao gồm:' % (ten_h))
        loigiai = (
            'Hình vuông $%s$ có $4$ trục đối xứng gồm $2$ đường thẳng chứa hai đường chéo ($%s%s, %s%s$) và $2$ đường thẳng đi qua trung điểm các cặp cạnh đối diện.'
            % (ten_h, a, c, b, d)
        )
    elif dang == 'trung_diem_cheo':
        ten_hv = random.choice(['ABCD', 'MNPQ', 'PQRS'])
        va, vb, vc, vd = ten_hv[0], ten_hv[1], ten_hv[2], ten_hv[3]
        da = '$%s%s$, $%s%s$, $IK$, $JL$' % (va, vc, vb, vd)
        s = [
            '$%s%s$, $%s%s$, $IJ$, $KL$' % (va, vc, vb, vd),
            '$%s%s$, $%s%s$, $IK$, $JL$' % (va, vb, vc, vd),
            '$IJ$, $JK$, $KL$, $LI$',
            '$%s%s$, $%s%s$' % (va, vc, vb, vd)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình vuông $%s$. Gọi $I, J, K, L$ lần lượt là trung điểm của các cạnh $%s%s, %s%s, %s%s, %s%s$. Bốn trục đối xứng của hình vuông $%s$ là các đường thẳng nào sau đây?'
            % (ten_hv, va, vb, vb, vc, vc, vd, vd, va, ten_hv)
        )
        loigiai = (
            'Hai đường chéo của hình vuông là $%s%s, %s%s$. Hai đường thẳng nối trung điểm các cặp cạnh đối diện là $IK$ (nối trung điểm $%s%s$ và $%s%s$) và $JL$ (nối trung điểm $%s%s$ và $%s%s$). Vậy bốn trục đối xứng là $%s%s$, $%s%s$, $IK$, $JL$.'
            % (va, vc, vb, vd, va, vb, vc, vd, vb, vc, vd, va, va, vc, vb, vd)
        )
    else:
        da = 'Hình vuông có vô số trục đối xứng vì mọi đường thẳng qua tâm đều là trục đối xứng'
        s = [
            'Hình vuông có đúng $4$ trục đối xứng',
            'Mỗi đường chéo của hình vuông là một trục đối xứng',
            'Mỗi đường thẳng đi qua trung điểm hai cạnh đối diện của hình vuông là một trục đối xứng'
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = ('Phát biểu nào sau đây là SAI về trục đối xứng của hình vuông $%s$ cạnh $%s$ cm?' % (ten_h, canh))
        loigiai = (
            'Chỉ có hình tròn mới có vô số trục đối xứng; hình vuông chỉ có đúng $4$ trục đối xứng là $2$ đường chéo và $2$ đường nối trung điểm hai cặp cạnh đối diện.'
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
