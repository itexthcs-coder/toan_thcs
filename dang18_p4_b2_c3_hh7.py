# -*- coding: utf-8 -*-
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
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang18_p4_b2_c3_hh7(self):
    # Dạng 18: Ứng dụng thực tế - Thiết kế cầu thang gỗ
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        ang_san = random.choice([32, 35, 38, 40, 42, 45])
        
        noidungcauhoi = ('''Một thợ mộc đóng một chiếc cầu thang gỗ thẳng. Các bậc thang nằm ngang được gắn vào thanh dầm nghiêng (cốn thang) $AB$. Biết thanh dầm nghiêng $AB$ tạo với mặt sàn nhà nằm ngang $Ax$ một góc nhọn $\\widehat{xAB} = %s^{\\circ}$. Để mặt bậc thang $BC$ luôn nằm ngang (tức là song song với mặt sàn nhà $Ax$, tia $BC$ và tia $Ax$ nằm cùng phía đối với đường thẳng $AB$), người thợ mộc phải cắt mộng ở đầu mỗi bậc thang sao cho góc nhọn tạo bởi mặt bậc thang $BC$ và phần kéo dài lên trên của thanh dầm nghiêng bằng bao nhiêu độ? Giải thích cách tính.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (x) at (4.5,0);
\\coordinate (B) at (2.2,1.8);
\\coordinate (D) at (3.67,3.0);
\\coordinate (C) at (5.2,1.8);
\\draw[line width=1pt] (A)--(x) node[right] {$x$};
\\draw[line width=1pt] (A)--(D) node[above] {$D$};
\\draw[line width=1pt] (B)--(C) node[right] {$C$};
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[above left] {$B$};
\\end{tikzpicture}
\\end{center}''' % (ang_san))
        
        ang_tu_bc = 180 - ang_san
        
        loigiai = ('''Gọi tia $BD$ là phần kéo dài lên trên của thanh dầm nghiêng $AB$ (tia đối của tia $BA$).\\\\
Ta mô hình hóa mặt sàn nhà là tia $Ax$, mặt bậc thang là tia $BC$ và thanh dầm nghiêng là đường thẳng $AD$.\\\\
Để mặt bậc thang $BC$ song song với mặt sàn nhà $Ax$ ($BC // Ax$), theo dấu hiệu nhận biết hai đường thẳng song song, cặp góc đồng vị $\\widehat{DBC}$ và $\\widehat{xAB}$ tạo bởi đường thẳng $AD$ cắt hai đường thẳng $BC$ và $Ax$ phải bằng nhau.\\\\
Do đó, ta có:\\\\
$\\widehat{DBC} = \\widehat{xAB} = %s^{\\circ}$.\\\\
(Ngoài ra, góc tù $\\widehat{ABC}$ tạo bởi mặt bậc thang với phần dưới của thanh dầm là $\\widehat{ABC} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$).\\\\
Vậy người thợ mộc phải cắt mộng sao cho góc nhọn tạo bởi mặt bậc thang và phần kéo dài của thanh dầm nghiêng bằng $%s^{\\circ}$.'''
                   % (ang_san, ang_san, ang_tu_bc, ang_san))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
