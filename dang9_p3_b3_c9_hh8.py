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

def bt_dang9_p3_b3_c9_hh8(self):
    # Dạng 9: Tính chu vi hình thang vuông khi biết đáy nhỏ, cạnh bên vuông góc và cạnh bên xiên
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (9, 12, 15)]
        hp0, nh0, np0 = random.choice(bo_ba)
        k = randint(1, 5)
        hp = k * hp0
        mq = k * nh0
        np_val = k * np0
        mn = randint(5, 25)
        pq = mn + hp
        chu_vi = mn + np_val + pq + mq
        np_sq = np_val ** 2
        mq_sq = mq ** 2
        hp_sq = hp ** 2
        kq_str = str(chu_vi)

        noidungcauhoi = ('''Cho hình thang vuông $MNPQ$ ($\\widehat{M} = \\widehat{Q} = 90^\\circ$) có $MN = %s~\\text{cm}$, $MQ = %s~\\text{cm}$ và cạnh bên $NP = %s~\\text{cm}$. Biết $PQ > MN$, tính chu vi của hình thang vuông $MNPQ$ (đơn vị: $\\text{cm}$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (Q) at (0,0);
        \\coordinate (P) at (4.2,0);
        \\coordinate (H) at (2.4,0);
        \\coordinate (M) at (0,2.2);
        \\coordinate (N) at (2.4,2.2);
        \\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;
        \\draw[line width=1pt, dashed] (N)--(H);
        \\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0) (2.4,0.22)--(2.62,0.22)--(2.62,0);
        \\fill (M) circle (1pt) node[above left] {$M$};
        \\fill (N) circle (1pt) node[above right] {$N$};
        \\fill (P) circle (1pt) node[below right] {$P$};
        \\fill (Q) circle (1pt) node[below left] {$Q$};
        \\fill (H) circle (1pt) node[below] {$H$};
        \\end{tikzpicture}
        \\end{center}''' % (mn, mq, np_val))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Kẻ $NH \\perp PQ$ tại $H$ ($H \\in PQ$).\\
        Tứ giác $MNHQ$ có $\\widehat{M} = \\widehat{Q} = \\widehat{NHQ} = 90^\\circ$ nên $MNHQ$ là hình chữ nhật.\\
        Suy ra $HQ = MN = %s~(\\text{cm})$ và $NH = MQ = %s~(\\text{cm})$.\\
        Áp dụng định lí Pythagore cho tam giác $NHP$ vuông tại $H$, ta có:\\
        $HP^2 = NP^2 - NH^2 = %s^2 - %s^2 = %s - %s = %s$.\\
        Suy ra $HP = \\sqrt{%s} = %s~(\\text{cm})$.\\
        Do $PQ > MN$ nên điểm $H$ nằm giữa $Q$ và $P$, suy ra:\\
        $PQ = HQ + HP = %s + %s = %s~(\\text{cm})$.\\
        Chu vi của hình thang vuông $MNPQ$ là:\\
        $C = MN + NP + PQ + MQ = %s + %s + %s + %s = %s~(\\text{cm})$.'''
                   % (mn, mq,
                      np_val, mq, np_sq, mq_sq, hp_sq,
                      hp_sq, hp,
                      mn, hp, pq,
                      mn, np_val, pq, mq, chu_vi))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
