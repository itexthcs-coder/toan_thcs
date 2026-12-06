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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang2_p3_b1_c4_hh7(self):
    # Dạng 2: Tìm số đo góc khi biết hiệu hai cặp góc trong tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            d1 = random.choice([10, 15, 20, 25, 30, 35, 40])
            d2 = random.choice([10, 15, 20, 25, 30, 35, 40])
            tu = 180 - d1 - 2 * d2
            if tu > 0 and tu % 3 == 0:
                goc_p = tu // 3
                goc_n = goc_p + d2
                goc_m = goc_n + d1
                if goc_m < 150:
                    break
        tong_d = d1 + 2 * d2
        kq_str = str(goc_p)

        noidungcauhoi = ('''Cho tam giác $MNP$ thỏa mãn $\\widehat{M} - \\widehat{N} = %s^\\circ$ và $\\widehat{N} - \\widehat{P} = %s^\\circ$. Số đo góc $P$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (N) at (0,0);
        \\coordinate (P) at (4.5,0);
        \\coordinate (M) at (1.3,2.6);
        \\draw[line width=1pt] (M)--(N)--(P)--cycle;
        \\fill (M) circle (1pt) node[above] {$M$};
        \\fill (N) circle (1pt) node[left] {$N$};
        \\fill (P) circle (1pt) node[right] {$P$};
        \\end{tikzpicture}
        \\end{center}''' % (d1, d2))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Từ giả thiết $\\widehat{N} - \\widehat{P} = %s^\\circ$ suy ra $\\widehat{N} = \\widehat{P} + %s^\\circ$.\\*
        Từ giả thiết $\\widehat{M} - \\widehat{N} = %s^\\circ$ suy ra $\\widehat{M} = \\widehat{N} + %s^\\circ = \\widehat{P} + %s^\\circ + %s^\\circ = \\widehat{P} + %s^\\circ$.\\*
        Xét tam giác $MNP$, theo định lí tổng ba góc trong một tam giác ta có:
        $$\\widehat{M} + \\widehat{N} + \\widehat{P} = 180^\\circ$$
        $$(\\widehat{P} + %s^\\circ) + (\\widehat{P} + %s^\\circ) + \\widehat{P} = 180^\\circ$$
        $$3\\widehat{P} + %s^\\circ = 180^\\circ$$
        $$3\\widehat{P} = 180^\\circ - %s^\\circ = %s^\\circ$$
        $$\\widehat{P} = %s^\\circ : 3 = %s^\\circ.$$
        Vậy số đo góc $P$ bằng $%s^\\circ$.'''
        % (d2, d2, d1, d1, d2, d1, d1 + d2, d1 + d2, d2, tong_d, tong_d, tu, tu, goc_p, goc_p))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
