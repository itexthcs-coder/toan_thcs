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

def bt_dang10_p3_b3_c9_hh8(self):
    # Dạng 10: Tính độ dài cạnh còn lại của tứ giác có hai đường chéo vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            ab = randint(3, 15)
            bc = randint(3, 18)
            cd = randint(5, 20)
            ad_sq = ab**2 + cd**2 - bc**2
            if ad_sq > 4:
                ad = math.isqrt(ad_sq)
                if ad * ad == ad_sq:
                    break
        ab_sq = ab ** 2
        bc_sq = bc ** 2
        cd_sq = cd ** 2
        tong_sq = ab_sq + cd_sq
        kq_str = str(ad)

        noidungcauhoi = ('''Cho tứ giác $ABCD$ có hai đường chéo $AC$ và $BD$ vuông góc với nhau tại $O$. Biết $AB = %s~\\text{cm}$, $BC = %s~\\text{cm}$, $CD = %s~\\text{cm}$. Tính độ dài cạnh $AD$ (đơn vị: $\\text{cm}$).\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (O) at (0,0);
        \\coordinate (A) at (-1.5,0);
        \\coordinate (C) at (2.3,0);
        \\coordinate (B) at (0,1.4);
        \\coordinate (D) at (0,-1.8);
        \\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);
        \\draw[line width=1pt] (0,0.2)--(0.2,0.2)--(0.2,0);
        \\fill (A) circle (1pt) node[left] {$A$};
        \\fill (B) circle (1pt) node[above] {$B$};
        \\fill (C) circle (1pt) node[right] {$C$};
        \\fill (D) circle (1pt) node[below] {$D$};
        \\fill (O) circle (1pt) node[below left] {$O$};
        \\end{tikzpicture}
        \\end{center}''' % (ab, bc, cd))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Áp dụng định lí Pythagore cho bốn tam giác vuông $OAB, OBC, OCD, ODA$ vuông tại $O$, ta có:\\
        \\begin{center}
        \\begin{tabular}{|c|c|}
        \\hline
        Tam giác vuông & Hệ thức Pythagore \\\\
        \\hline
        $\\Delta OAB$ vuông tại $O$ & $AB^2 = OA^2 + OB^2$ \\\\
        \\hline
        $\\Delta OCD$ vuông tại $O$ & $CD^2 = OC^2 + OD^2$ \\\\
        \\hline
        $\\Delta OBC$ vuông tại $O$ & $BC^2 = OB^2 + OC^2$ \\\\
        \\hline
        $\\Delta ODA$ vuông tại $O$ & $AD^2 = OA^2 + OD^2$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}
        Cộng từng vế hai đẳng thức đầu và hai đẳng thức sau, ta được:\\
        $AB^2 + CD^2 = OA^2 + OB^2 + OC^2 + OD^2 = AD^2 + BC^2$.\\
        Thay $AB = %s~\\text{cm}$, $BC = %s~\\text{cm}$, $CD = %s~\\text{cm}$ vào hệ thức trên, ta có:\\
        $%s^2 + %s^2 = AD^2 + %s^2$\\
        $%s + %s = AD^2 + %s$\\
        $AD^2 = %s - %s = %s$.\\
        Vì $AD > 0$ nên $AD = \\sqrt{%s} = %s~(\\text{cm})$.'''
                   % (ab, bc, cd,
                      ab, cd, bc,
                      ab_sq, cd_sq, bc_sq,
                      tong_sq, bc_sq, ad_sq,
                      ad_sq, ad))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
