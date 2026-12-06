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

def bt_dang7_p3_b1_c4_hh7(self):
    # Dạng 7: Góc giữa đường cao và tia phân giác xuất phát từ cùng một đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            goc_b = random.choice([62, 66, 70, 72, 74, 76, 80, 82, 84])
            goc_c = random.choice([24, 28, 30, 32, 34, 36, 40, 42, 46])
            if goc_b > goc_c and (goc_b - goc_c) % 2 == 0 and goc_b + goc_c < 160:
                break
        goc_a = 180 - goc_b - goc_c
        goc_bad = goc_a // 2
        goc_bah = 90 - goc_b
        goc_had = goc_bad - goc_bah
        kq_str = str(goc_had)

        noidungcauhoi = ('''Cho tam giác $ABC$ có $\\widehat{B} = %s^\\circ$ và $\\widehat{C} = %s^\\circ$. Kẻ đường cao $AH$ và tia phân giác $AD$ của góc $A$ ($H, D \\in BC$). Số đo góc $\\widehat{HAD}$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (B) at (0,0);
        \\coordinate (C) at (5.0,0);
        \\coordinate (A) at (1.2,2.8);
        \\coordinate (H) at (1.2,0);
        \\coordinate (D) at (2.1,0);
        \\draw[line width=1pt] (A)--(B)--(C)--cycle;
        \\draw[line width=1pt] (A)--(H) (A)--(D);
        \\fill (A) circle (1pt) node[above] {$A$};
        \\fill (B) circle (1pt) node[left] {$B$};
        \\fill (C) circle (1pt) node[right] {$C$};
        \\fill (H) circle (1pt) node[below] {$H$};
        \\fill (D) circle (1pt) node[below] {$D$};
        \\end{tikzpicture}
        \\end{center}''' % (goc_b, goc_c))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Xét tam giác $ABC$, theo định lí tổng ba góc trong một tam giác ta có:
        $$\\widehat{BAC} = 180^\\circ - \\widehat{B} - \\widehat{C} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ.$$
        Vì $AD$ là tia phân giác của góc $\\widehat{BAC}$ nên:
        $$\\widehat{BAD} = \\dfrac{\\widehat{BAC}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ.$$
        Xét tam giác $ABH$ vuông tại $H$, hai góc nhọn phụ nhau nên:
        $$\\widehat{BAH} = 90^\\circ - \\widehat{B} = 90^\\circ - %s^\\circ = %s^\\circ.$$
        Vì $\\widehat{BAH} < \\widehat{BAD}$ ($%s^\\circ < %s^\\circ$) nên tia $AH$ nằm giữa hai tia $AB$ và $AD$. Do đó:
        $$\\widehat{HAD} = \\widehat{BAD} - \\widehat{BAH} = %s^\\circ - %s^\\circ = %s^\\circ.$$
        Vậy số đo góc $\\widehat{HAD}$ bằng $%s^\\circ$.'''
        % (goc_b, goc_c, goc_a, goc_a, goc_bad, goc_b, goc_bah,
           goc_bah, goc_bad, goc_bad, goc_bah, goc_had, goc_had))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
