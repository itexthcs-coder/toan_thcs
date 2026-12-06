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

def bt_dang2_p2_b1_c3_hh7(self):
    # Dạng 2: Tính số đo các góc tạo bởi hai đường thẳng cắt nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_tu = random.choice([105, 110, 115, 120, 125, 130, 135, 140])
        goc_nhon = 180 - goc_tu
        tong_dd = 2 * goc_tu
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (I) at (0,0);\n"
            "\\coordinate (A) at (-2.4,0);\n"
            "\\coordinate (B) at (2.4,0);\n"
            "\\coordinate (C) at (-1.1,2.0);\n"
            "\\coordinate (D) at (1.1,-2.0);\n"
            "\\draw[line width=1pt] (A)--(B) (C)--(D);\n"
            "\\fill (I) circle (1pt) node[above right] {$I$};\n"
            "\\node[left] at (A) {$a$};\n"
            "\\node[right] at (B) {$b$};\n"
            "\\node[above left] at (C) {$c$};\n"
            "\\node[below right] at (D) {$d$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        
        noidungcauhoi = (
            "Cho hai đường thẳng $ab$ và $cd$ cắt nhau tại điểm $I$ sao cho $\\widehat{aIc} = %s^\\circ$ (như hình vẽ).%s"
            % (goc_tu, hinh_ve)
        )
        
        da_a_d = "\\True Góc $\\widehat{bId}$ và góc $\\widehat{aIc}$ là hai góc đối đỉnh"
        da_a_s = "Góc $\\widehat{bId}$ và góc $\\widehat{aIc}$ là hai góc kề bù"
        lg_a = (
            "Vì hai đường thẳng $ab$ và $cd$ cắt nhau tại $I$ nên tia $Ib$ là tia đối của tia $Ia$ và tia $Id$ là tia đối của tia $Ic$. Do đó $\\widehat{bId}$ và $\\widehat{aIc}$ là hai góc đối đỉnh."
        )
        
        da_b_d = "\\True Số đo góc $\\widehat{bId}$ bằng $%s^\\circ$" % goc_tu
        da_b_s = "Số đo góc $\\widehat{bId}$ bằng $%s^\\circ$" % goc_nhon
        lg_b = (
            "Vì $\\widehat{bId}$ và $\\widehat{aIc}$ là hai góc đối đỉnh nên chúng bằng nhau, suy ra $\\widehat{bId} = \\widehat{aIc} = %s^\\circ$." % goc_tu
        )
        
        da_c_d = "\\True Góc $\\widehat{aId}$ và góc $\\widehat{bIc}$ có cùng số đo là $%s^\\circ$" % goc_nhon
        da_c_s = "Góc $\\widehat{aId}$ và góc $\\widehat{bIc}$ có cùng số đo là $%s^\\circ$" % goc_tu
        lg_c = (
            "Vì $\\widehat{aIc}$ và $\\widehat{aId}$ là hai góc kề bù nên $\\widehat{aIc} + \\widehat{aId} = 180^\\circ \\Rightarrow \\widehat{aId} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\"
            "Mà $\\widehat{bIc}$ và $\\widehat{aId}$ là hai góc đối đỉnh nên $\\widehat{bIc} = \\widehat{aId} = %s^\\circ$."
            % (goc_tu, goc_nhon, goc_nhon)
        )
        
        da_d_d = "\\True Tổng số đo hai góc $\\widehat{aIc}$ và $\\widehat{bId}$ bằng $%s^\\circ$" % tong_dd
        da_d_s = "Tổng số đo hai góc $\\widehat{aIc}$ và $\\widehat{bId}$ bằng $180^\\circ$"
        lg_d = (
            "Tổng số đo hai góc $\\widehat{aIc}$ và $\\widehat{bId}$ là: $\\widehat{aIc} + \\widehat{bId} = %s^\\circ + %s^\\circ = %s^\\circ$."
            % (goc_tu, goc_tu, tong_dd)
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
