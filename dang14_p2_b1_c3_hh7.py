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

def bt_dang14_p2_b1_c3_hh7(self):
    # Dạng 14: Hai tia phân giác của hai góc kề nhau bất kì
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        aob = random.choice([100, 110, 120, 130, 140])
        aoc = random.choice([30, 36, 40, 44, 50])
        boc = aob - aoc
        moc = aoc // 2
        noc = boc // 2
        mon = moc + noc
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (2.5,0);\n"
            "\\coordinate (M) at (2.3,0.9);\n"
            "\\coordinate (C) at (1.8,1.7);\n"
            "\\coordinate (N) at (0.3,2.3);\n"
            "\\coordinate (B) at (-1.3,2.0);\n"
            "\\draw[line width=1pt] (O)--(A) (O)--(M) (O)--(C) (O)--(N) (O)--(B);\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\node[right] at (A) {$A$};\n"
            "\\node[above right] at (M) {$M$};\n"
            "\\node[above right] at (C) {$C$};\n"
            "\\node[above] at (N) {$N$};\n"
            "\\node[above left] at (B) {$B$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho góc $\\widehat{AOB} = %s^\\circ$. Vẽ tia $OC$ nằm trong góc $\\widehat{AOB}$ sao cho $\\widehat{AOC} = %s^\\circ$. Gọi $OM, ON$ lần lượt là tia phân giác của các góc $\\widehat{AOC}$ và $\\widehat{BOC}$ (như hình vẽ).%s"
            % (aob, aoc, hinh_ve)
        )
        
        da_a_d = "\\True Số đo góc $\\widehat{BOC}$ bằng $%s^\\circ$" % boc
        da_a_s = "Số đo góc $\\widehat{BOC}$ bằng $%s^\\circ$" % (boc + 10)
        lg_a = (
            "Vì tia $OC$ nằm trong góc $\\widehat{AOB}$ nên $\\widehat{AOC} + \\widehat{BOC} = \\widehat{AOB} \\Rightarrow \\widehat{BOC} = %s^\\circ - %s^\\circ = %s^\\circ$."
            % (aob, aoc, boc)
        )
        
        da_b_d = "\\True Tia $OC$ nằm giữa hai tia $OM$ và $ON$"
        da_b_s = "Tia $OM$ nằm giữa hai tia $OC$ và $ON$"
        lg_b = (
            "Vì $OM$ nằm giữa $OA, OC$ và $ON$ nằm giữa $OC, OB$ nên hai tia $OM, ON$ nằm về hai phía đối với tia $OC$, tức là tia $OC$ nằm giữa hai tia $OM$ và $ON$."
        )
        
        da_c_d = "\\True Số đo góc $\\widehat{MON}$ bằng $%s^\\circ$" % mon
        da_c_s = "Số đo góc $\\widehat{MON}$ bằng $%s^\\circ$" % aob
        lg_c = (
            "Ta có $\\widehat{MOC} = \\dfrac{1}{2}\\widehat{AOC} = %s^\\circ$ và $\\widehat{CON} = \\dfrac{1}{2}\\widehat{BOC} = %s^\\circ$.\\\\"
            "Vì tia $OC$ nằm giữa hai tia $OM$ và $ON$ nên $\\widehat{MON} = \\widehat{MOC} + \\widehat{CON} = %s^\\circ + %s^\\circ = %s^\\circ$."
            % (moc, noc, moc, noc, mon)
        )
        
        da_d_d = "\\True Tia $OC$ không phải là tia phân giác của góc $\\widehat{MON}$"
        da_d_s = "Tia $OC$ là tia phân giác của góc $\\widehat{MON}$"
        lg_d = (
            "Vì $\\widehat{MOC} = %s^\\circ \\neq \\widehat{CON} = %s^\\circ$ nên tia $OC$ không phải là tia phân giác của góc $\\widehat{MON}$."
            % (moc, noc)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
