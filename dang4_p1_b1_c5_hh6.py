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

def bt_dang4_p1_b1_c5_hh6(self):
    # Dạng 4: Trục đối xứng của hình tròn
    dang = random.choice(['so_truc', 'mota', 'tikz_duong', 'chon_sai'])
    tam = random.choice(['O', 'I', 'M', 'K'])
    r = random.choice([3, 4, 5, 6, 8])

    if dang == 'so_truc':
        da = 'Vô số'
        s = ['$1$', '$2$', '$4$', '$8$', '$0$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình tròn tâm $%s$ bán kính $R = %s$ cm có bao nhiêu trục đối xứng?' % (tam, r))
        loigiai = (
            'Mỗi đường thẳng đi qua tâm $%s$ đều là một trục đối xứng của hình tròn. Có vô số đường thẳng đi qua $%s$ nên hình tròn có vô số trục đối xứng.'
            % (tam, tam)
        )
    elif dang == 'mota':
        da = 'Mỗi đường thẳng đi qua tâm $%s$' % (tam)
        s = [
            'Mỗi đường thẳng bất kì cắt hình tròn',
            'Chỉ có đúng hai đường kính vuông góc nhau',
            'Mỗi đường thẳng tiếp xúc với đường tròn',
            'Chỉ có một đường thẳng nằm ngang đi qua $%s$' % (tam)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Trục đối xứng của hình tròn tâm $%s$ bán kính $%s$ cm là:' % (tam, r))
        loigiai = (
            'Theo nhận xét trong bài học, mỗi đường thẳng đi qua tâm $%s$ là một trục đối xứng của hình tròn tâm $%s$.'
            % (tam, tam)
        )
    elif dang == 'tikz_duong':
        labels = ['d_1', 'd_2', 'd_3', 'd_4']
        random.shuffle(labels)
        lb_true, lb_f1, lb_f2, lb_f3 = labels[0], labels[1], labels[2], labels[3]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (%s) at (0,0);\n'
            '\\draw[line width=1pt] (%s) circle (1.6);\n'
            '\\draw[line width=1pt, dashed] (-1.9,-1.1)--(1.9,1.1) node[above right] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (-1.8,0.9)--(1.8,0.9) node[right] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (-1.8,-1.6)--(1.8,-1.6) node[right] {$%s$};\n'
            '\\draw[line width=1pt, dashed] (1.1,-1.8)--(1.1,1.8) node[above] {$%s$};\n'
            '\\fill (%s) circle (1.2pt) node[below right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (tam, tam, lb_true, lb_f1, lb_f2, lb_f3, tam, tam)
        )
        noidungcauhoi = (
            'Cho hình tròn tâm $%s$ như hình vẽ dưới đây. Đường thẳng nào là một trục đối xứng của hình tròn tâm $%s$?\n%s'
            % (tam, tam, tikz)
        )
        da = 'Đường thẳng $%s$' % (lb_true)
        das1 = 'Đường thẳng $%s$' % (lb_f1)
        das2 = 'Đường thẳng $%s$' % (lb_f2)
        das3 = 'Đường thẳng $%s$' % (lb_f3)
        loigiai = (
            'Trục đối xứng của hình tròn tâm $%s$ là đường thẳng đi qua tâm $%s$. Quan sát hình vẽ, chỉ có đường thẳng $%s$ đi qua tâm $%s$.'
            % (tam, tam, lb_true, tam)
        )
    else:
        da = 'Hình tròn tâm $%s$ chỉ có $2$ trục đối xứng' % (tam)
        s = [
            'Mọi đường thẳng đi qua tâm $%s$ đều là trục đối xứng của hình tròn' % (tam),
            'Hình tròn tâm $%s$ có vô số trục đối xứng' % (tam),
            'Đường thẳng không đi qua tâm $%s$ không thể là trục đối xứng của hình tròn' % (tam)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = ('Khẳng định nào sau đây là SAI khi nói về hình tròn tâm $%s$ bán kính $%s$ cm?' % (tam, r))
        loigiai = (
            'Hình tròn tâm $%s$ có vô số trục đối xứng (mọi đường thẳng đi qua tâm $%s$), không phải chỉ có $2$ trục đối xứng.'
            % (tam, tam)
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
