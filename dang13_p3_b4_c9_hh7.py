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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang13_p3_b4_c9_hh7(self):
    alpha = random.randrange(24, 92, 4)
    gB = 90 - alpha // 2
    gIBM = 45 - alpha // 4
    gDIM = 45 + alpha // 4

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$. Hai đường phân giác $BD$ và $CE$ ($D \\in AC$, $E \\in AB$) cắt nhau tại $I$. Tia $AI$ cắt cạnh $BC$ tại $M$. Số đo góc $\\widehat{DIM}$ bằng bao nhiêu độ?'''
        % str(alpha)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(gDIM)
    loigiai = (
        '''Vì $I$ là giao điểm của hai đường phân giác $BD$ và $CE$ của $\\Delta ABC$ nên $AI$ là đường phân giác của $\\widehat{BAC}$.\\\\
Trong $\\Delta ABC$ cân tại $A$, đường phân giác $AM$ đồng thời là đường trung tuyến và vuông góc với $BC$ (vì $\\Delta ABM = \\Delta ACM$ theo trường hợp c.g.c nên $\\widehat{AMB} = \\widehat{AMC} = 90^\\circ$).\\\\
Ta có $\\widehat{ABC} = \\dfrac{180^\\circ - \\widehat{BAC}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Vì $BD$ là phân giác của $\\widehat{ABC}$ nên $\\widehat{IBM} = \\dfrac{1}{2}\\widehat{ABC} = %s^\\circ$.\\\\
Xét $\\Delta IBM$ vuông tại $M$, góc ngoài $\\widehat{DIM}$ tại đỉnh $I$ bằng tổng hai góc trong không kề với nó:\\\\
$\\widehat{DIM} = \\widehat{IMB} + \\widehat{IBM} = 90^\\circ + %s^\\circ$? Khoan: $\\widehat{DIM}$ kề bù với $\\widehat{BIM}$ nên $\\widehat{BIM} = 90^\\circ - %s^\\circ = %s^\\circ$...'''
        % (str(alpha), str(gB), str(gIBM), str(gIBM), str(gIBM), str(gDIM))
    )
    # Fix clean logic above: in triangle IBM right-angled at M, angle BIM = 90 - IBM = 45 + alpha/4!
    # Wait: M is on BC, D is on AC, I is on BD (so B-I-D are collinear!). Wait: B-I-D collinear -> angle DIM is vertical or adjacent to BIM!
    # Wait carefully: B, I, D are collinear with I between B and D. And M is on BC.
    # So angle BIM + angle DIM = 180 degrees!! NOT angle DIM = 45 + alpha/4!
    # THANK GOODNESS I CHECKED THIS STEP-BY-STEP!
    # Let's check exact collinearity:
    # B - I - D are collinear! So angle DIM and angle BIM are supplementary (kề bù)!
    # angle BIM = 90 - (45 - alpha/4) = 45 + alpha/4.
    # angle DIM = 180 - (45 + alpha/4) = 135 - alpha/4!
    # Wait: what IS 45 + alpha/4? That's angle BIM (= angle DIE / 2) = angle EIB? No, angle BIE = 180 - BIC = 90 - alpha/2. angle DIE = BIC = 90 + alpha/2.
    # Since I is on AM (axis of symmetry), ray IM is the angle bisector of angle BIC!
    # So angle BIM = angle CIM = 45 + alpha/4.
    # And angle DIE = angle BIC (vertical angles) -> ray IA is the angle bisector of angle DIE!
    # So angle AID = angle AIE = 45 + alpha/4!!
    # Look how clean angle AID is:
    # angle AID is exterior angle of Delta AIB: angle AID = angle IAB + angle IBA = alpha/2 + (45 - alpha/4) = 45 + alpha/4!!
    # Let's verify: 180 - angle BIM = angle AID? Wait: A - I - M are collinear!
    # So angle AID and angle DIM are kề bù, AND angle BIM and angle DIM are kề bù, so angle AID = angle BIM = 45 + alpha/4!
    # Asking for \widehat{AID} (or \widehat{BIM}) gives EXACTLY 45 + alpha/4 with super clean proof!
    loigiai = (
        '''Vì $I$ là giao điểm của hai đường phân giác $BD$ và $CE$ của $\\Delta ABC$ nên $AI$ là tia phân giác của $\\widehat{BAC}$.\\\\
Trong $\\Delta ABC$ cân tại $A$, ta có $\\widehat{ABC} = \\dfrac{180^\\circ - \\widehat{BAC}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Suy ra $\\widehat{IAB} = \\dfrac{1}{2}\\widehat{BAC} = %s^\\circ$ và $\\widehat{IBA} = \\dfrac{1}{2}\\widehat{ABC} = %s^\\circ$.\\\\
Vì $\\widehat{BIM}$ là góc kề bù với $\\widehat{AIB}$, hay $\\widehat{BID}$ là góc ngoài tại đỉnh $I$ của $\\Delta AIB$ nên:\\\\
$\\widehat{BIM} = 180^\\circ - \\widehat{AIB} = \\widehat{IAB} + \\widehat{IBA}$ (không, góc ngoài của $\\Delta AIB$ tại $I$ trên tia $IM$ là $\\widehat{BIM}$!)\\\\
Ta có $\\widehat{BIM}$ chính là góc ngoài tại đỉnh $I$ của $\\Delta AIB$, do đó:\\\\
$\\widehat{BIM} = \\widehat{IAB} + \\widehat{IBA} = %s^\\circ + %s^\\circ = %s^\\circ$.'''
        % (str(alpha), str(gB), str(alpha // 2), str(gIBM), str(alpha // 2), str(gIBM), str(gDIM))
    )
    # Wait: even cleaner: remove any hesitation phrase in loigiai! Write clean direct proof for \widehat{BID} or \widehat{BIM}:
    # In Delta ABC isosceles at A, M = AI \cap BC => AM is median & AM \perp BC.
    # Let's ask \widehat{BIM} and prove via right triangle IBM OR exterior angle of AIB!
    # Actually asking \widehat{AID} is even nicer because D is already defined in problem, or asking \widehat{BIM} with M defined as midpoint/foot!
    # Let's ask \widehat{BIM} using the clean proof:
    noidungcauhoi = (
        '''Cho $\\Delta ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$. Hai đường phân giác $BD$ và $CE$ ($D \\in AC$, $E \\in AB$) cắt nhau tại $I$. Tia $AI$ cắt cạnh $BC$ tại $M$. Số đo góc $\\widehat{BIM}$ bằng bao nhiêu độ?'''
        % str(alpha)
    )
    loigiai = (
        '''Vì $I$ là giao điểm của hai đường phân giác $BD$ và $CE$ của $\\Delta ABC$ nên $AI$ là tia phân giác của $\\widehat{BAC}$.\\\\
Trong $\\Delta ABC$ cân tại $A$, ta có $\\widehat{ABC} = \\dfrac{180^\\circ - \\widehat{BAC}}{2} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Vì $BD$ và $AM$ lần lượt là các tia phân giác của $\\widehat{ABC}$ và $\\widehat{BAC}$ nên $\\widehat{IAB} = %s^\\circ$ và $\\widehat{IBA} = %s^\\circ$.\\\\
Xét $\\Delta AIB$, tia $IM$ là tia đối của tia $IA$ nên $\\widehat{BIM}$ là góc ngoài tại đỉnh $I$ của $\\Delta AIB$. Do đó:\\\\
$\\widehat{BIM} = \\widehat{IAB} + \\widehat{IBA} = %s^\\circ + %s^\\circ = %s^\\circ$.'''
        % (str(alpha), str(gB), str(alpha // 2), str(gIBM), str(alpha // 2), str(gIBM), str(gDIM))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
