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

def bt_dang5_p3_b1_c4_hh7(self):
    # Dạng 5: Góc tạo bởi tia phân giác góc trong và tia phân giác góc ngoài
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_a = random.choice([42, 48, 52, 56, 60, 64, 68, 72, 76, 82, 88])
        goc_bmc = goc_a // 2
        kq_str = str(goc_bmc)

        noidungcauhoi = ('''Cho tam giác $ABC$ có $\\widehat{A} = %s^\\circ$. Tia phân giác của góc $B$ và tia phân giác của góc ngoài tại đỉnh $C$ cắt nhau tại $M$. Số đo góc $\\widehat{BMC}$ bằng bao nhiêu độ?
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (B) at (0,0);
        \\coordinate (C) at (3.2,0);
        \\coordinate (Cx) at (5.5,0);
        \\coordinate (A) at (1.1,2.6);
        \\coordinate (M) at (4.6,1.6);
        \\draw[line width=1pt] (A)--(B)--(Cx) (A)--(C);
        \\draw[line width=1pt] (B)--(M)--(C);
        \\fill (A) circle (1pt) node[above] {$A$};
        \\fill (B) circle (1pt) node[left] {$B$};
        \\fill (C) circle (1pt) node[below] {$C$};
        \\fill (M) circle (1pt) node[right] {$M$};
        \\node[below] at (5.3,0) {$x$};
        \\end{tikzpicture}
        \\end{center}''' % (goc_a))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $Cx$ là tia đối của tia $CB$. Khi đó $\\widehat{ACx}$ là góc ngoài tại đỉnh $C$ của tam giác $ABC$.\\*
        Theo định lí góc ngoài của tam giác ta có:
        $$\\widehat{ACx} = \\widehat{BAC} + \\widehat{ABC} = %s^\\circ + \\widehat{ABC}.$$
        Vì $CM$ là tia phân giác của góc $\\widehat{ACx}$ nên:
        $$\\widehat{MCx} = \\dfrac{\\widehat{ACx}}{2} = \\dfrac{%s^\\circ + \\widehat{ABC}}{2} = %s^\\circ + \\dfrac{\\widehat{ABC}}{2}.$$
        Mặt khác, $BM$ là tia phân giác của góc $\\widehat{ABC}$ nên $\\widehat{MBC} = \\dfrac{\\widehat{ABC}}{2}$.\\*
        Xét tam giác $MBC$ có $\\widehat{MCx}$ là góc ngoài tại đỉnh $C$, nên:
        $$\\widehat{MCx} = \\widehat{BMC} + \\widehat{MBC} \\Rightarrow \\widehat{BMC} = \\widehat{MCx} - \\widehat{MBC} = \\left(%s^\\circ + \\dfrac{\\widehat{ABC}}{2}\\right) - \\dfrac{\\widehat{ABC}}{2} = %s^\\circ.$$
        Vậy số đo góc $\\widehat{BMC}$ bằng $%s^\\circ$.'''
        % (goc_a, goc_a, goc_bmc, goc_bmc, goc_bmc, goc_bmc))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
